import datetime

def get_user_datetime():
    user_input = input("Please enter the current date and time (YYYY-MM-DD HH:MM): ")
    try:
        user_dt = datetime.datetime.strptime(user_input, "%Y-%m-%d %H:%M")
        return user_dt
    except ValueError:
        print("Invalid format. Please use YYYY-MM-DD HH:MM.")
        return get_user_datetime()

def motivate(user_dt):
    print(f"\nHello! Today is {user_dt.strftime('%A, %B %d, %Y at %I:%M %p')}.")
    print("Remember: Every day is a new opportunity to grow and achieve your goals! 🚀")

def self_test():
    # Simulate a test with a fixed date and time
    test_input = "2024-06-01 15:30"
    try:
        test_dt = datetime.datetime.strptime(test_input, "%Y-%m-%d %H:%M")
        print("Self-test: Input accepted.")
        motivate(test_dt)
        print("Self-test passed.")
    except Exception as e:
        print("Self-test failed:", e)

if __name__ == "__main__":
    # Uncomment the next line to run the self-test
    # self_test()
    user_dt = get_user_datetime()
    motivate(user_dt)