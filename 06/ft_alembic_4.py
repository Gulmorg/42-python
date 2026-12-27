import alchemy

print(alchemy.create_air())
try:
    print(alchemy.create_earth())  # type: ignore
except AttributeError:
    print("Succesfully caught exception.")
