from rest_framework.throttling import UserRateThrottle


class MyThrottle(UserRateThrottle):
    rate = '5/minute'
