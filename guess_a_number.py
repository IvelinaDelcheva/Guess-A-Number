from random import randint


class NUmberOutOfRangeError(Exception):
    pass


def check_number_range(user_num):
    if not 1 <= user_num <= 100:
        raise NUmberOutOfRangeError('The number must be between 1 and 100!')


def get_user_input():
    while True:
        try:
            user_number = int(input('Guess a number (1-100): '))
            check_number_range(user_number)
        except ValueError:
            print('Enter a valid number!')
        except NUmberOutOfRangeError as e:
            print(e)
        else:
            return user_number


def check_user_num(user_n, computer_n):
    if user_n == computer_n:
        return 'You guessed it!'
    elif user_n < computer_n:
        return 'Too low!'
    elif user_n > computer_n:
        return 'Too high!'


def play():
    computer_number = randint(1, 100)
    print(computer_number)

    while True:
        user_number = get_user_input()
        print(check_user_num(user_number, computer_number))

        if user_number == computer_number:
            break


def main():
    while True:
        user_choice = input('Please choose 1 to play or 2 to quit!: ')

        if user_choice == '1':
            play()
        elif user_choice == '2':
            print('Thank you for playing!')
            break
        else:
            print('Please choose a valid option!')


if __name__ == '__main__':
    main()
