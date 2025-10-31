try:
    import pushbullet
    print('Pushbullet library is installed')
except ImportError:
    print('Pushbullet library is NOT installed')

try:
    from pushbullet import Pushbullet
    print('Pushbullet class is available')
except ImportError:
    print('Pushbullet class is NOT available')