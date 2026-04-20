###################################################### CONFIGURE YOUR TOOLS HERE ######################################################


# >>>>>>>>>>> Easy Apply Questions & Inputs <<<<<<<<<<<

from config.env_loader import env

first_name = env("FIRST_NAME")
middle_name = env("MIDDLE_NAME")
last_name = env("LAST_NAME")
phone_number = env("PHONE_NUMBER")
current_city = env("CURRENT_CITY")

street = env("STREET")
state = env("STATE")
zipcode = env("ZIPCODE")
country = env("COUNTRY", "United States")

ethnicity = env("ETHNICITY")       # "Decline", "Hispanic/Latino", "Asian", "Black or African American", "White", "Other"
gender = env("GENDER")             # "Male", "Female", "Other", "Decline"
disability_status = env("DISABILITY_STATUS", "No")   # "Yes", "No", "Decline"
veteran_status = env("VETERAN_STATUS", "No")         # "Yes", "No", "Decline"
##


'''
For string variables followed by comments with options, only use the answers from given options.
Some valid examples are:
* variable1 = "option1"         # "option1", "option2", "option3" or ("" to not select). Answers are case sensitive.#
* variable2 = ""                # "option1", "option2", "option3" or ("" to not select). Answers are case sensitive.#

Other variables are free text. No restrictions other than compulsory use of quotes.
Some valid examples are:
* variable3 = "Random Answer 5"         # Enter your answer. Eg: "Answer1", "Answer2"

Invalid inputs will result in an error!
'''



