from . import (
    auth,
    headers,
    subscriptions,
    users
)

def get_routers():
    modules = [auth, headers, subscriptions, users]

    return [api_module.router for api_module in modules]

