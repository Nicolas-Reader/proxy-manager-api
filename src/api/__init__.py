from . import (
    auth,
    headers,
    subscriptions,
    users,
    sub_groups,
    links
)

def get_routers():
    modules = [auth, headers, subscriptions, users, sub_groups, links]

    return [api_module.router for api_module in modules]

