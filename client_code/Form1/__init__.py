from ._anvil_designer import Form1Template
from anvil import *
import anvil.server

class Form1(Form1Template):
  def __init__(self, **properties):
    self.SITE_TO_RACKS = {
      "Ashburn, VA":       [("Production","prod"), ("Lab","lab")],
      "New York City, NY": [("Production","prod")],      # one option
      "Dallas, TX":        [("Production","prod")],      # one option
      "Los Angeles, CA":   [("Production","prod"), ("Lab","lab")],
    }
    try:
      self.init_components(**properties)

      # ---- keep your normal init code below this line ----
      # (dropdown setup, event handlers, etc.)
      # self.SITE_TO_RACKS = {...}
      # self.drop_down_1.items = ...
      # self._refresh_drop_down_2()
      # ----------------------------------------------------

    except Exception:
      err = traceback.format_exc()
      print(err)                # goes to server logs/stdout
      alert(err, large=True, title="Init error")  # pops an on-page dialog

    # Start state for second dropdown (no placeholder row)
    self.drop_down_2.include_none_item = None  # if present in your editor; otherwise leave as-is

    # First dropdown: labels = values
    self.drop_down_1.items = list(self.SITE_TO_RACKS.keys())
    self.drop_down_1.selected_value = self.drop_down_1.items[0]

    # Wire and populate
    self.drop_down_1.set_event_handler('change', self.drop_down_1_change)
    self._refresh_drop_down_2()

  def _refresh_drop_down_2(self):
    site = self.drop_down_1.selected_value
    options = self.SITE_TO_RACKS.get(site, [])
    self.drop_down_2.items = options

    if options:
      self.drop_down_2.selected_value = options[0][1]
      self.drop_down_2.enabled = (len(options) > 1)   # disable if only one choice
    else:
      self.drop_down_2.selected_value = None
      self.drop_down_2.enabled = False

  def drop_down_1_change(self, **event_args):
    self._refresh_drop_down_2()

  def button_go_click(self, **event_args):
    site = self.drop_down_1.selected_value
    rack = self.drop_down_2.selected_value
    self.button_go.text, self.button_go.enabled = "Working...", False
    try:
      result = anvil.server.call("trigger_pipeline", site, rack)
      Notification(f"Done: {result.get('id', result)}").show()
    except Exception as e:
      Notification(f"Error: {e}", style="danger").show()
    finally:
      self.button_go.text, self.button_go.enabled = "Go", True

