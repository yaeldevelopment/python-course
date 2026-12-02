import os

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Permission to read emails and change their labels
SCOPES = ["https://www.googleapis.com/auth/gmail.modify"]

CREDENTIALS_FILE = "credentials.json"  # downloaded from Google Cloud Console
TOKEN_FILE = "token.json"              # created automatically after first login


def get_gmail_service():
    """Log in to Gmail and return a service object for calling the API."""
    creds = None

    # If we logged in before, load the saved token
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)

    # If there is no valid token, refresh it or log in again
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            # Opens a browser window for you to approve access
            flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_FILE, SCOPES)
            creds = flow.run_local_server(port=0)

        # Save the token so we don't need to log in next time
        with open(TOKEN_FILE, "w") as token:
            token.write(creds.to_json())

    return build("gmail", "v1", credentials=creds)


def ensure_labels(service, prefix, names):
    """Make sure a label "{prefix}/{name}" exists for each name.
    Returns a dict {name: label_id}."""
    # Get all labels that already exist in the account
    result = service.users().labels().list(userId="me").execute()
    existing = {label["name"]: label["id"] for label in result.get("labels", [])}

    label_ids = {}
    for name in names:
        full_name = f"{prefix}/{name}"

        if full_name in existing:
            # Label already exists, just use its ID
            label_ids[name] = existing[full_name]
        else:
            # Create the missing label
            new_label = service.users().labels().create(
                userId="me", body={"name": full_name}
            ).execute()
            label_ids[name] = new_label["id"]
            print(f"Created label: {full_name}")

    return label_ids


def get_header(headers, name):
    """Find a header (like 'From' or 'Subject') in the message headers list."""
    for header in headers:
        if header["name"] == name:
            return header["value"]
    return "(none)"


def fetch_unsorted(service, limit, our_label_ids):
    """Return up to `limit` inbox messages (newest first) that don't have
    any of our labels yet. Each message is a dict: id, from, subject, snippet."""
    results = []
    page_token = None

    while len(results) < limit:
        # Gmail returns message IDs newest-first, up to 100 per page
        response = service.users().messages().list(
            userId="me", labelIds=["INBOX"], maxResults=100, pageToken=page_token
        ).execute()

        for msg in response.get("messages", []):
            # Only headers + labels + snippet, not the full email body
            data = service.users().messages().get(
                userId="me",
                id=msg["id"],
                format="metadata",
                metadataHeaders=["From", "Subject"],
            ).execute()

            # Skip messages we already sorted
            if any(label in our_label_ids for label in data.get("labelIds", [])):
                continue

            headers = data["payload"]["headers"]
            results.append({
                "id": data["id"],
                "from": get_header(headers, "From"),
                "subject": get_header(headers, "Subject"),
                "snippet": data.get("snippet", ""),
            })

            if len(results) >= limit:
                break

        # Move to the next page, or stop if there are no more pages
        page_token = response.get("nextPageToken")
        if not page_token:
            break

    return results
