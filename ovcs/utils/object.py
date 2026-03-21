"""
File: object.py
Author: Ashutosh Panigrahy
Created: 2026-03-05
Description:
NOTE: keep it working & simple
"""

class VersionControlObject:

    def __init__(self, data=None):
        if data is not None:
            self.deserialize(data)
        else:
            self.create_object()


    def create_object(self):
        pass

    def read_from(self):
        pass

    def write_to(self):
        pass

    def serialize(self):
        pass

    def deserialize(self, data):
        pass
