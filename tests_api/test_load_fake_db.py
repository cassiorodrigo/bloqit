import pytest

from src.load_joson import load_fake_db, generate_all_of_entity


@pytest.mark.parametrize(
    ['type', 'expected', 'key'],
    [
        ('bloqs', 'Luitton Vouis Champs Elysées', 'title'),
        ('lockers', 'CLOSED', 'status'),
        ('rents', 'CREATED', 'status')
    ]
)
def test_load_fake_db(type, expected, key):
    content = load_fake_db(type)
    assert expected in content[0].get(key)

def test_get_all_bloqs():
    assert 'Luitton Vouis Champs Elysées' in [bloq for bloq in generate_all_of_entity('bloqs')][0].title