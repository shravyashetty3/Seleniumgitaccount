import pytest
# def test_login():
#     print("login executing")
#
# @pytest.mark.sanity
# def test_regoster():
#     print("refoster executing")
#
# def test_signup():
#     print("signup executing")

@pytest.mark.smoke
def test_login():
    print("login executing")

@pytest.mark.sanity
def test_reg():
    print("reg executing")

@pytest.mark.regression
def test_signup():
    print("signup executing")

@pytest.mark.regression
def test_logout():
    print("logout executing")