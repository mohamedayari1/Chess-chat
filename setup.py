#!/usr/bin/env python

"""The setup script."""

from setuptools import setup, find_packages

_HYPHEN_E_DOT='-e .'

def _get_requirements(file_path):
    with open(file_path, 'r') as f:
        requirements = []
        for line in f.readlines():
            line = line.strip()
            if not line.startswith('#') and line:
                requirements.append(line)
        if _HYPHEN_E_DOT in requirements:
            requirements.remove(_HYPHEN_E_DOT)
        return requirements

with open('README.rst') as readme_file:
    readme = readme_file.read()

with open('HISTORY.rst') as history_file:
    history = history_file.read()

requirements = _get_requirements("requirements.txt")

test_requirements = _get_requirements("requirements_test.txt")

setup(
    author="Mohamed Elhedi Ben Yedder",
    author_email='mohamedelhedi.benyedder@gmail.com',
    python_requires='>=3.6',
    classifiers=[
        'Development Status :: 2 - Pre-Alpha',
        'Intended Audience :: Developers',
        'Natural Language :: English',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.6',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
    ],
    description="package that helps creating chatbots for chess",
    install_requires=requirements,
    long_description=readme + '\n\n' + history,
    include_package_data=True,
    keywords='chess_chat',
    name='chess_chat',
    packages=find_packages(include=['chess_chat', 'chess_chat.*']),
    test_suite='tests',
    tests_require=test_requirements,
    url='https://github.com/CoachessAI/chess_chat',
    version='0.1.0',
    zip_safe=False,
)
