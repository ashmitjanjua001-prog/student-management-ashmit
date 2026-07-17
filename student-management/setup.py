from setuptools import setup, find_packages

setup(
    name="student_management_ashmit",
    version="1.0.0",
    packages=find_packages(),
    install_requires=["pytest"],
    entry_points={
        "console_scripts": [
            "student-management=main:main",
        ],
    },
)
