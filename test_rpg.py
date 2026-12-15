from rpg import HealthPotion, Inventory, Person, Wizard


def test_person_init():
    p = Person("Arthur")
    assert p.name == "Arthur"
    assert p.life_points == 100
    assert p.is_dead() is False


def test_person_hit_and_death():
    attacker = Person("A")
    target = Person("B")
    attacker.hit(target)
    assert target.life_points == 90
    assert attacker.life_points == 100
    assert target.is_dead() is False

    target.life_points = 0
    assert target.is_dead() is True
    target.life_points = -5
    assert target.is_dead() is True


def test_wizard_hit_and_return():
    wizard = Wizard("M")
    target = Person("B")
    assert wizard.life_points == 80
    result = wizard.hit(target)
    assert target.life_points == 85
    assert result is target


def test_health_potion():
    potion = HealthPotion()
    person = Person("B")
    person.life_points = 40
    potion.was_used_by(person)
    assert person.life_points == 50


def test_inventory_add_and_get():
    inv = Inventory()
    assert inv.get_objects() == []
    potion = HealthPotion()
    inv.add_object(potion)
    assert inv.get_objects() == [potion]
    assert len(inv.get_objects()) == 1