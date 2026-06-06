from cs50p.synbank.project import deposit, withdraw, transfer
import pytest


def test_deposit():
    assert deposit(100, 50) == 150



def test_withdraw():
    assert withdraw(100, 50) == 50



def test_withdraw_error():
    with pytest.raises(ValueError):
        withdraw(100, 200)



def test_transfer():
    assert transfer(500, 200) == 300



def test_transfer_error():
    with pytest.raises(ValueError):
        transfer(100, 500)
