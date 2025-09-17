import anvil.secrets
import anvil.server, anvil.http, anvil.secrets

BASE   = (anvil.secrets.get_secret("GITLAB_BASE_URL") or "https://gitlab.com").rstrip("/")
TOKEN  = anvil.secrets.get_secret("GITLAB_TOKEN")
PROJ   = anvil.secrets.get_secret("GITLAB_PROJECT_ID")
REF = anvil.secrets.get_secret("GITLAB_PROJECT_REF")
HEADERS = {"PRIVATE-TOKEN": TOKEN, "Content-Type": "application/www-form-urlencoded"}

@anvil.server.callable
def trigger_pipeline(site, rack):
  # Example: pass selections as CI variables
  url = f"{BASE}/api/v4/projects/{PROJ}/pipeline"
  body = {"ref": {REF}, "variables": {"SITE": site, "RACK": rack}}
  r = anvil.http.request(url, method="POST", headers=HEADERS, json=body, timeout=30)
  return r.get_json() if 200 <= r.status < 300 else {"error": r.status, "body": r.get_bytes().decode()}

# This is a server module. It runs on the Anvil server,
# rather than in the user's browser.
#
# To allow anvil.server.call() to call functions here, we mark
# them with @anvil.server.callable.
# Here is an example - you can replace it with your own:
#
# @anvil.server.callable
# def say_hello(name):
#   print("Hello, " + name + "!")
#   return 42
#
