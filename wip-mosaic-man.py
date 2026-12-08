#!/usr/bin/env python3

#this will be a script, ran as a command,
#to help manage the mosaic system 

import sys

print("Welcome to the Mosaic Manager Script. Run help or enter a command.")
while True:
  cmd = input("<mosaic> ")

  if cmd == "help":
    "gpm - package manager" #ignore this, GPM hasnt been integrated yet.
  else:
    print("bad input! run help for commands")
