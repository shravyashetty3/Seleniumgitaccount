import time

import pytest

# @pytest.fixture()
# def greet():
#     print("Good morning")
#
# def test_login(greet):
#     print("login executing")
#
# def test_logout(greet):
#     print("logout executing")
#
# ## collected 2 items
# ## test_fixtures.py::test_login    Good morning        login executing     PASSED
# ## test_fixtures.py::test_logout   Good morning        logout executing    PASSED

##################################################################################################

# @pytest.fixture()
# def greet():
#     print("Good morning")
#
# def test_login(greet):
#     print("login executing")
#
# def test_reg():
#     print("reg executing")
#
# def test_logout(greet):
#     print("logout executing")
#
# ## collected 3 items
# ## test_fixtures.py::test_login    Good morning        login executing     PASSED
# ## test_fixtures.py::test_reg                          reg executing       PASSED
# ## test_fixtures.py::test_logout   Good morning        logout executing    PASSED

'''
Since we are not passing greet to the test_reg, the fixture will not be applied for test_reg
'''

# ##################################################################################################
#
# @pytest.fixture()
# def greet():
#     time.sleep(2)
#     print("Good morning")
#
# def test_login(greet):
#     print("login executing")
#
# def test_reg():
#     print("reg executing")
#
# def test_logout(greet):
#     print("logout executing")
#

##################################################################################################

# @pytest.fixture()
# def greet():
#     print("Good morning")           ## setup
#     yield
#     print("Good evening")           ## teardown
#
# def test_login(greet):
#     print("login executing")
#
# def test_reg(greet):
#     print("reg executing")
#
# def test_logout(greet):
#     print("logout executing")

## collected 3 items
## test_fixtures.py::test_login    Good morning        login executing     PASSEDGood evening
## test_fixtures.py::test_reg      Good morning        reg executing       PASSEDGood evening
## test_fixtures.py::test_logout   Good morning        logout executing    PASSEDGood evening

'''
NOTE    :   The operations before yield will execute before the execution of the test_function
            The operations after yield will execute after the execution of the test_function
'''

##################################################################################################

@pytest.fixture()
def greet():
    print("Good morning")

@pytest.fixture()
def display():
    yield
    print("Good evening")

def test_login(greet):
    print("login executing")

def test_logout(display):
    print("logout executing")
#
# ## collected 2 items
# ## test_fixtures.py::test_login        Good morning        login executing     PASSED
# ## test_fixtures.py::test_logout                           logout executing    PASSEDGood evening




















































































