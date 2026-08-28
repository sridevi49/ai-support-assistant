from google.genai import Client
import inspect

client = Client()

print("\n=== CLIENT METHODS ===")
print([m[0] for m in inspect.getmembers(client, inspect.ismethod)])

print("\n=== CLIENT ATTRIBUTES ===")
print(dir(client))

print("\n=== MODEL OBJECT ===")
print(dir(client.models))

print("\n=== RAW OBJECT METHODS (deep inspection) ===")
for name, obj in inspect.getmembers(client):
    if inspect.ismethod(obj) or inspect.isfunction(obj):
        print("METHOD:", name)
