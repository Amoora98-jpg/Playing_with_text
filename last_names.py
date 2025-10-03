authors = "Audre Lorde,Gabriela Mistral,Jean Toomer,An Qi,Walt Whitman,Shel Silverstein,Carmen Boullosa,Kamala Suraiyya,Langston Hughes,Adrienne Rich,Nikki Giovanni"
#Here we want to split last names only to make new list
#But first we make a new list from the sting containing fist and last names separated
author_names = authors.split(",")
print(author_names)
#Here our function to make the desired list
def last_names(lst):
  # fisrt, make an empty list
  result = []
  # Then iterate through input list
  for name in lst:
    # Splitting each item to make a new list contains first name separated from last name
    name1= name.split()
    # Appending last name to the empty list. Note slicing using negative index
    result.append(name1[-1])
    # then return the newly formed list
  return result

# Example

author_last_names = last_names(author_names)
print(author_last_names)
