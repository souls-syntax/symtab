#!/usr/bin/env python3

# 1. I will first write a function which reads members.json and then
# build a class of members which will include their name, their GH id and their GH link
#
# 2. then their would be a jinja file where all the members list will be passed.
#
# 3. Inside the jinja file being built we will take their GH link and fetch their pfp and
# make cards out of their stuff
#
# 4. decorating and stuff will be lirena job


import json
from jinja2 import Environment, FileSystemLoader
from dataclasses import dataclass
import os

@dataclass
class Member:
    name: str
    gh: str
    url: str

    @property
    def avatar_url(self):
        return f"https://github.com/{self.gh}.png"

BASE_DIR = os.path.dirname(__file__)

def load_members(path: str) -> list[Member]:
    with open(path, 'r') as f:
        data = json.load(f)
    return [Member(**entry) for entry in data]

def build():
    members = load_members('members.json')
    env = Environment(loader=FileSystemLoader(os.path.join(BASE_DIR,'templates')))
    template = env.get_template('base.html.jinja')
    html = template.render(members=members)
    os.makedirs('dist', exist_ok=True)
    with open('dist/index.html', 'w') as f:
        f.write(html)

if __name__ == '__main__':
    build()
