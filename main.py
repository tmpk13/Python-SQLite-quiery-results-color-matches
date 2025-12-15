import pandas as pd
import re
import sqlite3

def color_matches(string_in:str, match_str:str, result_color:str="32"):
  """ Return string with regex matches colored with terminal colors
  Args:
    string_in (string): String to color
    match_str (string): Regex string to match
    result_color (string): Terminal color code to use for matches
  """
  # I think lambda is clearer than this
  # result_str = re.sub(search_str, f"""\033[{result_color}m\\g<0>\033[0m""", input_str)
  
  return re.sub(match_str, lambda m : f"""\033[{result_color}m{m.group()}\033[0m""", string_in)

def sq(query_string:str, conn:"Connection", search_str:str|list="", result_color:str="92", pretty:bool=False, **kwargs):
  """ Quiery SQLite3 db, and return results colored with terminal color codes
  Args:
    query_string (str): SQL quiery 
    conn (Connection): SQLite connection: sqlite3.connect(<db>)
    search_str (str|list): String to seach for in SQL quiery results
    result_color (string): Terminal color code for matches
    pretty (bool): Use tabulate to make outlines for tables

    kwargs: Set args search_str, result_color, pretty via keyword arguments
  """
  
  # Quiery database storing the results in a data frame
  df = pd.read_sql_query(query_string, conn)
  
  # Convert data frame to string
  input_str = ""

  if pretty:
    input_str = df.to_markdown(tablefmt='rounded_grid')
  else:
    input_str = df.to_string();

  # String for results
  result_str = "";
  

  # Set values from key word arguments if they are set
  kwargs_k = {
      "search_str":search_str,
      "result_color":result_color,
      "pretty":pretty
  }
  for k, v in kwargs.items():
    if kwargs_k[k]:
      kwargs_k[k] = v

  
  # Use input [["<string>", "[color]"], ...]
  # or ["<string>", ...]
  # or "<string>"
  if search_str:
    if type(search_str) == list:

      # Evaluate each item in the search string
      for item in search_str:
        
        # If item is a list use:
        #   first item as string to match
        #   second item as color for matches
        if type(item) == list:
          # Set match string to first item 
          match_str = item[0]
          # If there are two items set color
          if len(item) > 1:
            result_color = item[1]
        elif type(item) == str:
          # If the 
          match_str = item
        
        # Find matches and color each match
        input_str = color_matches(input_str, match_str, result_color)
      # Set result to return
      result_str = input_str
    elif type(search_str) == str:
      # From search string return the string with matches in color
      # Set result to return
      result_str = color_matches(input_str, search_str, result_color)

  else:
    # If no search string just return the result without color
    result_str = input_str
  
  return result_str
