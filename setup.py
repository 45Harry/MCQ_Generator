from setuptools import find_packages, setup


setup(
    name='mcqgenerator',
    version='0.0.1',
    author='Harry'
    author_email='harrysmart499@gmail.com',
    install_requires=['groq','langchain','streamlit','python-dotenv',"PyPDF2"],
    package=find_packages()
)