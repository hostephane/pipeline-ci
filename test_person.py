from person import Person, Wizard


def test_person_init():
    p = Person("Arthur")
    assert p.name == "Arthur"
    assert p.life_points == 100
    assert p.is_dead() is False


def test_person_hit():
    attacker = Person("Arthur")
    target = Person("Lancelot")
    attacker.hit(target)
    assert target.life_points == 90
    assert attacker.life_points == 100


def test_is_dead():
    p = Person("Arthur")
    p.life_points = 1
    assert p.is_dead() is False
    p.life_points = 0
    assert p.is_dead() is True
    p.life_points = -10
    assert p.is_dead() is True


def test_wizard_init():
    w = Wizard("Merlin")
    assert w.name == "Merlin"
    assert w.life_points == 80
    assert w.is_dead() is False


def test_wizard_hit():
    wizard = Wizard("Merlin")
    target = Person("Arthur")
    returned = wizard.hit(target)
    assert target.life_points == 85
    assert returned is target