from setuptools import setup, find_packages
setup(name="examforge", version="0.1.0",
    description="AI-powered Chinese exam paper generator",
    author="suoyinjv", packages=find_packages(),
    install_requires=["requests"],
    entry_points={"console_scripts": ["examforge=examforge.cli:main"]})
