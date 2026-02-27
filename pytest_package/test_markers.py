'''
Markers :   To group the testcases, we go for markers
            There are 2 types
            *   inbuilt marker
            *   custom marker

'''

import pytest

def test_login():
    print("login executing")

@pytest.mark.sanity
def test_reg():
    print("reg executing")

@pytest.mark.sanity
def test_signup():
    print("signup executing")

def test_logout():
    print("logout executing")

## In terminal -->  pytest test_markers.py -vs -m="sanity"
## collected 4 items / 2 deselected / 2 selected
## test_markers.py::test_reg       reg executing       PASSED
## test_markers.py::test_signup    signup executing    PASSED

###########################################################################################

# @pytest.mark.smoke
# def test_login():
#     print("login executing")
#
# @pytest.mark.sanity
# def test_reg():
#     print("reg executing")
#
# @pytest.mark.regression
# def test_signup():
#     print("signup executing")
#
# @pytest.mark.regression
# def test_logout():
#     print("logout executing")
#
# ## In terminal
# ## pytest test_markers.py -vs -m="sanity"                   --> test_reg will execute
# ## pytest test_markers.py -vs -m="smoke"                    --> test_login will execute
# ## pytest test_markers.py -vs -m="regression"               --> test_signup and test_logout will execute
# ## pytest test_markers.py -vs -m="sanity and smoke"         --> None
# ## pytest test_markers.py -vs -m="sanity and regression"    --> None
# ## pytest test_markers.py -vs -m="regression and smoke"     --> None
# ## pytest test_markers.py -vs -m="sanity or smoke"          --> test_login and test_reg will execute
# ## pytest test_markers.py -vs -m="sanity or regression"     --> test_reg, test_signup and test_logout will execute
# ## pytest test_markers.py -vs -m="regression or smoke"      --> test_login, test_signup and test_logout will execute
# ## pytest test_markers.py -vs -m="not sanity"               --> test_login, test_signup and test_logout will execute
# ## pytest test_markers.py -vs -m="not smoke"                --> test_reg, test_signup and test_logout will execute
# ## pytest test_markers.py -vs -m="not regression"           --> test_login and test_reg will execute

###########################################################################################

@pytest.mark.sanity
@pytest.mark.smoke
def test_login():
    print("login executing")

@pytest.mark.sanity
def test_reg():
    print("reg executing")

@pytest.mark.smoke
@pytest.mark.regression
def test_signup():
    print("signup executing")

@pytest.mark.regression
def test_logout():
    print("logout executing")

## In terminal
## pytest test_markers.py -vs -m="sanity"                   --> test_login and test_reg will execute
## pytest test_markers.py -vs -m="smoke"                    --> test_login  and test_signup will execute
## pytest test_markers.py -vs -m="regression"               --> test_signup and test_logout will execute
## pytest test_markers.py -vs -m="sanity and smoke"         --> test_login will execute
## pytest test_markers.py -vs -m="sanity and regression"    --> None
## pytest test_markers.py -vs -m="regression and smoke"     --> test_signup will execute
## pytest test_markers.py -vs -m="sanity or smoke"          --> test_login test_reg, and test_signup will execute
## pytest test_markers.py -vs -m="sanity or regression"     --> all 4 will execute
## pytest test_markers.py -vs -m="regression or smoke"      --> test_login, test_signup and test_logout will execute
## pytest test_markers.py -vs -m="not sanity"               --> test_signup and test_logout will execute
## pytest test_markers.py -vs -m="not smoke"                --> test_reg and test_logout will execute
## pytest test_markers.py -vs -m="not regression"           --> test_login and test_reg will execute
























































































