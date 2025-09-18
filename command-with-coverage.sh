#!/bin/bash

keploy gen --sourceFilePath="myvar/math.py" \
 --testFilePath="tests/unit/test_math.py" \
 --testCommand="python -m pytest ./tests/ --cov=myvar --cov-report=xml" \
 --coverageReportPath="coverage.xml"