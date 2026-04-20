
###################################################### APPLICATION INPUTS ######################################################


# >>>>>>>>>>> Easy Apply Questions & Inputs <<<<<<<<<<<

# Give an relative path of your default resume to be uploaded. If file in not found, will continue using your previously uploaded resume in LinkedIn.
from config.env_loader import env, env_int
default_resume_path = env("DEFAULT_RESUME_PATH", "")

# What do you want to answer for questions that ask about years of experience you have, this is different from current_experience? 
years_of_experience = env("YEARS_OF_EXPERIENCE", "0")

# Do you need visa sponsorship now or in future?
require_visa = env("REQUIRE_VISA", "Yes")

# What is the link to your portfolio website, leave it empty as "", if you want to leave this question unanswered
website = env("WEBSITE", "")

# Please provide the link to your LinkedIn profile.
linkedIn = env("LINKEDIN_PROFILE", "")

# What is the status of your citizenship?
us_citizenship = env("US_CITIZENSHIP", "")



## SOME ANNOYING QUESTIONS BY COMPANIES 🫠 ##

# What to enter in your desired salary question (American and European), What is your expected CTC (South Asian and others)?, only enter in numbers as some companies only allow numbers,
desired_salary = env_int("DESIRED_SALARY", 100000)
'''
Note: If question has the word "lakhs" in it (Example: What is your expected CTC in lakhs), 
then it will add '.' before last 5 digits and answer. Examples: 
* 2400000 will be answered as "24.00"
* 850000 will be answered as "8.50"
And if asked in months, then it will divide by 12 and answer. Examples:
* 2400000 will be answered as "200000"
* 850000 will be answered as "70833"
'''

# What is your current CTC? Some companies make it compulsory to be answered in numbers...
current_ctc = env_int("CURRENT_CTC", 100000)
'''
Note: If question has the word "lakhs" in it (Example: What is your current CTC in lakhs), 
then it will add '.' before last 5 digits and answer. Examples: 
* 2400000 will be answered as "24.00"
* 850000 will be answered as "8.50"
# And if asked in months, then it will divide by 12 and answer. Examples:
# * 2400000 will be answered as "200000"
# * 850000 will be answered as "70833"
'''

# (In Development) # Currency of salaries you mentioned. Companies that allow string inputs will add this tag to the end of numbers. Eg: 
# currency = "INR"                 # "USD", "INR", "EUR", etc.

# What is your notice period in days?
notice_period = env_int("NOTICE_PERIOD", 0)
'''
Note: If question has 'month' or 'week' in it (Example: What is your notice period in months), 
then it will divide by 30 or 7 and answer respectively. Examples:
* For notice_period = 66:
  - "66" OR "2" if asked in months OR "9" if asked in weeks
* For notice_period = 15:"
  - "15" OR "0" if asked in months OR "2" if asked in weeks
* For notice_period = 0:
  - "0" OR "0" if asked in months OR "0" if asked in weeks
'''

# Your LinkedIn headline in quotes Eg: "Software Engineer @ Google, Masters in Computer Science", "Recent Grad Student @ MIT, Computer Science"
linkedin_headline = "Data Scientist with 5+ years of experience | ML Pipelines, LLM/RAG Systems, GenAI, MLOps | M.S. Data Science" # "Headline" or "" to leave this question unanswered

# Your summary in quotes, use \n to add line breaks if using single quotes "Summary".You can skip \n if using triple quotes """Summary"""
linkedin_summary = """
Data Scientist with 5+ years of experience building end-to-end ML pipelines, LLM-powered applications, and scalable APIs across manufacturing, legal, and analytics domains. Deep expertise in RAG systems, GenAI, Agentic AI workflows, MLOps, FastAPI, and multi-provider AI architectures (Claude, Gemini, GPT-4) with production deployments on AWS and Azure. Currently at The Lisinski Law Firm developing forecasting models and real-time analytics pipelines. M.S. in Data Science from Bowling Green State University.
"""

'''
Note: If left empty as "", the tool will not answer the question. However, note that some companies make it compulsory to be answered. Use \n to add line breaks.
''' 

# Your cover letter in quotes, use \n to add line breaks if using single quotes "Cover Letter".You can skip \n if using triple quotes """Cover Letter""" (This question makes sense though)
cover_letter = """
Hi Team,

I've always believed that data science isn't just about algorithms but solving human problems. Over the past six years, I've channeled this belief into building systems that turn raw data into decisions, whether it's optimizing inventory forecasting, streamlining legal operations, or revolutionizing hiring processes. Today, I'm most excited about the frontier of large language models (LLMs) and retrieval-augmented generation (RAG), technologies that redefine how machines understand and interact with the world.

In my current role at The Lisinski Law Firm, I build forecasting models across 50,000+ active cases and deploy real-time analytics pipelines on Azure that help leadership make faster, better decisions. Before that, at THK Manufacturing, I designed high-performance APIs and predictive models that reduced lead time errors by 18%, improving supply chain efficiency across 5,000+ SKUs. Earlier, at PAGO Analytics, I built NLP-driven tools that automated resume parsing for 10,000+ candidates, cutting hiring cycle time by 30%.

Beyond my day-to-day work, I experiment with technologies that push AI's boundaries. I've built RAG systems to enhance chatbots with context-aware responses, leveraging tools like LangChain and vector databases to retrieve and synthesize information dynamically. AI agents also fascinate me. I've prototyped workflows where autonomous systems tackle multi-step tasks, from customer query resolution to intelligent ticket routing.

I'm not just looking for a job, I'm looking for a team as curious as I am. A place where we can build systems that don't just predict outcomes but understand them. If you're tackling challenges in AI-driven decision-making, let's talk. I'd love to bring my blend of experience, experimentation, and enthusiasm to your next big project.

Thank you for your time. I'm excited to hear from you!

Thanks a lot,
Naveen Morla
"""
##> ------ Dheeraj Deshwal : dheeraj9811 Email:dheeraj20194@iiitd.ac.in/dheerajdeshwal9811@gmail.com - Feature ------

# Your user_information_all letter in quotes, use \n to add line breaks if using single quotes "user_information_all".You can skip \n if using triple quotes """user_information_all""" (This question makes sense though)
# We use this to pass to AI to generate answer from information , Assuing Information contians eg: resume  all the information like name, experience, skills, Country, any illness etc. 
user_information_all ="""
Name: Naveen Morla
Phone: (419) 333 1085
Email: naveen.morla04@gmail.com
LinkedIn: linkedin.com/in/Naveen-Morla
GitHub: github.com/naveenmorla1901
Location: Columbus, Ohio, United States

PROFESSIONAL SUMMARY:
Data Scientist with 5+ years of experience building end-to-end ML pipelines, LLM-powered applications, and scalable APIs across manufacturing, legal, and analytics domains. Deep expertise in RAG systems, GenAI, Agentic AI workflows, MLOps, FastAPI, and multi-provider AI architectures (Claude, Gemini, GPT-4) with production deployments on AWS and Azure.

WORK EXPERIENCE:
- Data Scientist, Business Intelligence – The Lisinski Law Firm, LLC (June 2025 – Present): Forecasting models for 50,000+ active cases, LLM-based sentiment analysis, Power BI dashboards, FastAPI endpoints, CI/CD pipelines on Azure.
- Data Scientist/Software Engineer – THK Manufacturing of America, Inc. (Jan 2024 – Jun 2025): High-performance APIs with FastAPI, predictive models with PyTorch/TensorFlow improving forecasting by 18%, containerized microservices with Kubernetes/Docker handling 1TB+ daily data.
- Data Scientist – Pago Analytics, India (May 2019 – Apr 2021): Deep-learning resume parser with NLTK/SpaCy, automated Talent Acquisition System on AWS SageMaker, Power BI dashboards.
- Data Analyst – Knowledge Matrix Pvt Ltd, India (Mar 2018 – Feb 2019): ETL pipeline with Python/SQL/Spark/Hadoop processing 10M+ records, Tableau/Power BI dashboards on AWS.

EDUCATION:
M.S in Data Science, Bowling Green State University, Ohio (Aug 2021 – May 2023)

SKILLS:
Languages: Python, SQL, R, JavaScript, Scala
AI/ML: Machine Learning, Deep Learning, LLM Agents, RAG Systems, GenAI, Agentic AI, MLOps, NLP, Computer Vision
Frameworks: PyTorch, TensorFlow, Scikit-Learn, LangChain, LangGraph, Hugging Face, FastAPI, Flask, Docker, Kubernetes, PySpark, Apache Spark
LLM Stack: ChromaDB, FAISS, Pinecone, AWS Bedrock, OpenAI API, Anthropic API
Databases: PostgreSQL, MySQL, MongoDB, Snowflake, Databricks, Redshift, DynamoDB
Cloud: AWS (SageMaker, Bedrock, S3, EC2, Lambda), Azure (Functions, ML, CI/CD), GCP (Vertex AI, BigQuery), Oracle Cloud
Visualization: Power BI, Tableau, Matplotlib, Seaborn, Streamlit

CERTIFICATIONS:
Coursera: Python and Machine Learning, Introduction to Data Analytics
Udemy: Tableau, PowerBI, Django
Data Camp: Introduction to R programming

Citizenship: Non-citizen allowed to work for any employer (requires visa sponsorship)
"""
##<
'''
Note: If left empty as "", the tool will not answer the question. However, note that some companies make it compulsory to be answered. Use \n to add line breaks.
''' 

# Name of your most recent employer
recent_employer = env("RECENT_EMPLOYER", "")

# Example question: "On a scale of 1-10 how much experience do you have building web or mobile applications? 1 being very little or only in school, 10 being that you have built and launched applications to real users"
confidence_level = env("CONFIDENCE_LEVEL", "8")
##



# >>>>>>>>>>> RELATED SETTINGS <<<<<<<<<<<

## Allow Manual Inputs
# Should the tool pause before every submit application during easy apply to let you check the information?
pause_before_submit = True         # True or False, Note: True or False are case-sensitive
'''
Note: Will be treated as False if `run_in_background = True`
'''

# Should the tool pause if it needs help in answering questions during easy apply?
# Note: If set as False will answer randomly...
pause_at_failed_question = True    # True or False, Note: True or False are case-sensitive
'''
Note: Will be treated as False if `run_in_background = True`
'''
##

# Do you want to overwrite previous answers?
overwrite_previous_answers = False # True or False, Note: True or False are case-sensitive







############################################################################################################
'''
THANK YOU for using my tool 😊! Wishing you the best in your job hunt 🙌🏻!

Sharing is caring! If you found this tool helpful, please share it with your peers 🥺. Your support keeps this project alive.

Support my work on <PATREON_LINK>. Together, we can help more job seekers.

As an independent developer, I pour my heart and soul into creating tools like this, driven by the genuine desire to make a positive impact.

Your support, whether through donations big or small or simply spreading the word, means the world to me and helps keep this project alive and thriving.

Gratefully yours 🙏🏻,
Sai Vignesh Golla
'''
############################################################################################################