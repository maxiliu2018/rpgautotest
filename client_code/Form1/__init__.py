
from ._anvil_designer import Form1Template 
from anvil import * 

class Form1(Form1Template): 
  def __init__(self, **properties): 
    self.init_components(**properties)
    # Menu #1: a list of (label, value), where value is the list of items for menu #2
    self.drop_down_1.items = [
      ("Ashburn, VA",       [("Production","prod"), ("Lab","lab")]),
      ("New York City, NY", [("Production","prod")]),
      ("Dallas, TX",        [("Production","prod")]),
      ("Los Angeles, CA",   [("Production","prod"), ("Lab","lab")]),
    ]

    # Select first site by default
    if self.drop_down_1.items:
      self.drop_down_1.selected_value = self.drop_down_1.items[0][1]

    # Build menu #2 from the current site
    self._refresh_drop_down_2()

  def _refresh_drop_down_2(self):
    options = self.drop_down_1.selected_value or []
    self.drop_down_2.items = options

    if options:
      self.drop_down_2.selected_value = options[0][1]   # auto-pick first
      self.drop_down_2.enabled = len(options) > 1       # disable if only one
    else:
      self.drop_down_2.selected_value = None
      self.drop_down_2.enabled = False

  # Wire this in Design → select drop_down_1 → Properties → Events → change → type: drop_down_1_change
  def drop_down_1_change(self, **event_args):
    self._refresh_drop_down_2()
