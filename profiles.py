class UserProfile:
    def __init__(self, username, display_name):
        self.username = username
        self.display_name = display_name

    def save(self):
        with open('profiles.txt', 'a') as file:
            file.write(f'{self.username}|{self.display_name}\n')

def load_profile(username):
    try:
        with open('profiles.txt', 'r') as file:
            for line in file:
                saved_user, name = line.strip().split('|')
                if saved_user.lower() == username:
                    return UserProfile(saved_user, name)
    except FileNotFoundError:
        pass
    return None

def profile_menu():
    choice = input('1. Create profile  2. Open profile: ').strip()
    username = input('Username: ').strip().lower()
    profile = load_profile(username)
    if choice == '1':
        name = input('Display name: ').strip()
        if not (username and name) or '|' in username + name or profile:
            print('Use a new username and fill both fields without |')
            return None
        profile = UserProfile(username, name)
        profile.save()
    elif choice != '2':
        return None
    if profile:
        print(f'Welcome back, {profile.display_name}!')
        return {'username': profile.username, 'display_name': profile.display_name}
    else:
        print('Profile not found.')
        return None

def run_profile_menu():
    profile = profile_menu()
    if profile:
        return profile["display_name"]
    return None


if __name__ == "__main__":
    profile_menu()

