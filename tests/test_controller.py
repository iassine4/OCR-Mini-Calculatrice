import pytest  # Sert ici à utiliser pytest.approx pour comparer proprement des float.
from calculate.controller import Controller  # On importe le contrôleur que l'on veut tester.


def test_quit_without_infinite_loop(mocker):
    # On crée l'objet à tester.
    sut = Controller()

    # On simule un utilisateur qui tape directement "5" pour quitter.
    mock_get_user_input = mocker.patch(
        "calculate.view.View.get_user_input",
        return_value="5"
    )

    # On neutralise l'affichage du menu pour que le test reste silencieux.
    mocker.patch("calculate.view.View.print_menu")

    # On neutralise l'affichage du résultat, car ce test ne vérifie pas l'IHM.
    mocker.patch("calculate.view.View.print_result")

    # On neutralise le message de pause éventuel.
    mocker.patch("calculate.view.View.continue_message")

    # On lance la boucle principale du contrôleur.
    sut.run()

    # On vérifie que la saisie utilisateur a bien été demandée une seule fois.
    mock_get_user_input.assert_called_once()

    # Comme l'utilisateur quitte tout de suite, aucun calcul n'est effectué.
    assert sut.result is None


def test_addition(mocker):
    # On prépare la valeur que le faux calcul d'addition devra renvoyer.
    expected_value = 1.0

    # On crée l'objet à tester.
    sut = Controller()

    # On remplace la saisie utilisateur par une suite de réponses contrôlées.
    mock_get_user_input = mocker.patch("calculate.view.View.get_user_input")

    # 1er appel : choix du menu = addition.
    # 2e appel : opération saisie.
    # 3e appel : quitter le programme.
    mock_get_user_input.side_effect = ["1", "10+10", "5"]

    # On remplace la vraie addition par une version factice qui renvoie 1.0.
    mock_addition = mocker.patch(
        "calculate.operators.Operators.addition",
        return_value=expected_value
    )

    # On neutralise l'affichage du menu.
    mocker.patch("calculate.view.View.print_menu")

    # On neutralise l'affichage du résultat.
    mocker.patch("calculate.view.View.print_result")

    # On neutralise le message de pause.
    mocker.patch("calculate.view.View.continue_message")

    # On exécute le scénario complet.
    sut.run()

    # On vérifie que le contrôleur a bien appelé la méthode addition avec l'opération saisie.
    mock_addition.assert_called_once_with("10+10")

    # On vérifie que le résultat stocké par le contrôleur est bien celui renvoyé par le mock.
    assert sut.result == pytest.approx(expected_value)


def test_substraction(mocker):
    # On prépare la valeur que le faux calcul de soustraction devra renvoyer.
    expected_value = 2.0

    # On crée l'objet à tester.
    sut = Controller()

    # On remplace la saisie utilisateur par des réponses simulées.
    mock_get_user_input = mocker.patch("calculate.view.View.get_user_input")

    # 1er appel : choix du menu = soustraction.
    # 2e appel : opération saisie.
    # 3e appel : quitter le programme.
    mock_get_user_input.side_effect = ["2", "10-10", "5"]

    # On remplace la vraie soustraction par une version factice.
    mock_substraction = mocker.patch(
        "calculate.operators.Operators.substraction",
        return_value=expected_value
    )

    # On neutralise l'affichage du menu.
    mocker.patch("calculate.view.View.print_menu")

    # On neutralise l'affichage du résultat.
    mocker.patch("calculate.view.View.print_result")

    # On neutralise le message de pause.
    mocker.patch("calculate.view.View.continue_message")

    # On exécute le scénario.
    sut.run()

    # On vérifie que la bonne méthode a été appelée avec la bonne opération.
    mock_substraction.assert_called_once_with("10-10")

    # On vérifie que le résultat final du contrôleur correspond au retour du mock.
    assert sut.result == pytest.approx(expected_value)


def test_multiplication(mocker):
    # On prépare la valeur que le faux calcul de multiplication devra renvoyer.
    expected_value = 3.0

    # On crée l'objet à tester.
    sut = Controller()

    # On simule les entrées utilisateur.
    mock_get_user_input = mocker.patch("calculate.view.View.get_user_input")

    # 1er appel : choix du menu = multiplication.
    # 2e appel : opération saisie.
    # 3e appel : quitter le programme.
    mock_get_user_input.side_effect = ["3", "10*10", "5"]

    # On remplace la vraie multiplication par une version factice.
    mock_multiplication = mocker.patch(
        "calculate.operators.Operators.multiplication",
        return_value=expected_value
    )

    # On neutralise l'affichage du menu.
    mocker.patch("calculate.view.View.print_menu")

    # On neutralise l'affichage du résultat.
    mocker.patch("calculate.view.View.print_result")

    # On neutralise le message de pause.
    mocker.patch("calculate.view.View.continue_message")

    # On exécute le scénario.
    sut.run()

    # On vérifie que la bonne méthode a été appelée avec la bonne opération.
    mock_multiplication.assert_called_once_with("10*10")

    # On vérifie que le contrôleur a bien stocké la valeur renvoyée par le mock.
    assert sut.result == pytest.approx(expected_value)


def test_division(mocker):
    # On prépare la valeur que le faux calcul de division devra renvoyer.
    expected_value = 4.0

    # On crée l'objet à tester.
    sut = Controller()

    # On simule les saisies utilisateur.
    mock_get_user_input = mocker.patch("calculate.view.View.get_user_input")

    # 1er appel : choix du menu = division.
    # 2e appel : opération saisie.
    # 3e appel : quitter le programme.
    mock_get_user_input.side_effect = ["4", "10/10", "5"]

    # On remplace la vraie division par une version factice.
    mock_division = mocker.patch(
        "calculate.operators.Operators.division",
        return_value=expected_value
    )

    # On neutralise l'affichage du menu.
    mocker.patch("calculate.view.View.print_menu")

    # On neutralise l'affichage du résultat.
    mocker.patch("calculate.view.View.print_result")

    # On neutralise le message de pause.
    mocker.patch("calculate.view.View.continue_message")

    # On exécute le scénario.
    sut.run()

    # On vérifie que la bonne méthode a été appelée avec la bonne opération.
    mock_division.assert_called_once_with("10/10")

    # On vérifie que le résultat final correspond bien à la valeur renvoyée par le mock.
    assert sut.result == pytest.approx(expected_value)