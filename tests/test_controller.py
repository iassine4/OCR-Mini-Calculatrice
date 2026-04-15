import pytest

from calculate.controller import Controller

def test_quit_without_infinite_loop(mocker):
    sut = Controller()

    mocker.patch('calculate.view.View.get_user_input', return_value="5")
    mocker.patch('calculate.view.View.print_menu')
    mocker.patch('calculate.view.View.print_result')
    mocker.patch('calculate.view.View.continue_message')

    sut.run()

    assert sut.result is None


def test_addition(mocker):
    expected_value = 1.0
    sut = Controller()
    mock = mocker.patch('calculate.view.View.get_user_input')
    mock.side_effect = ["1", "10+10", "5"]
    mocker.patch('calculate.operators.Operators.addition',
        return_value = expected_value)
    mocker.patch('calculate.view.View.continue_message')

    sut.run()
    assert sut.result == pytest.approx(expected_value)

def test_substraction(mocker):
    expected_value = 2.0
    sut = Controller()
    mock = mocker.patch('calculate.view.View.get_user_input')
    mock.side_effect = ["2", "10-10", "5"]
    mocker.patch('calculate.operators.Operators.substraction',
        return_value = expected_value)
    mocker.patch('calculate.view.View.continue_message')

    sut.run()
    assert sut.result == pytest.approx(expected_value)

def test_multiplication(mocker):
    expected_value = 3.0
    sut = Controller()
    mock = mocker.patch('calculate.view.View.get_user_input')
    mock.side_effect = ["3", "10*10", "5"]
    mocker.patch('calculate.operators.Operators.multiplication',
        return_value = expected_value)
    mocker.patch('calculate.view.View.continue_message')

    sut.run()
    assert sut.result == pytest.approx(expected_value)

def test_division(mocker):
    expected_value = 4.0
    sut = Controller()
    mock = mocker.patch('calculate.view.View.get_user_input')
    mock.side_effect = ["4", "10/10", "5"]
    mocker.patch('calculate.operators.Operators.division',
        return_value = expected_value)
    mocker.patch('calculate.view.View.continue_message')

    sut.run()
    assert sut.result == pytest.approx(expected_value)

