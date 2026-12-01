from factories.users import create_user

def test_unique_users():
    users = [create_user() for _ in range(50)]
    assert len({user['email'] for user in users}) == 50

def test_synthetic_domain():
    assert create_user()['email'].endswith('@example.test')
