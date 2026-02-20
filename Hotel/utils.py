# functions for generating ids
import uuid

def standard_room_ids():
    prefix = 'STRMID-'

    i = 0
    while i < 15:
       
        i += 1
  
        standard_room_id = f"{prefix}{i}" 
        print(standard_room_id)
        
    
    return standard_room_id
        
def family_room_ids():
    prefix = 'FMRMID-'

    i = 0
    while i < 15:
       
        i += 1
  
        family_room_id = f"{prefix}{i}" 
        print(family_room_id)
    return family_room_id

def premium_room_ids():
    prefix = 'PMRMID-'

    i = 0
    while i < 15:
       
        i += 1
  
        premium_room_id = f"{prefix}{i}" 
        print(premium_room_id)
    return premium_room_id


def standard_suite_ids():
    prefix = 'STDSTID-'

    i = 0
    while i < 15:
       
        i += 1
  
        standard_suite_id = f"{prefix}{i}" 
        print(standard_suite_id)
    return standard_suite_id



def executive_suite_ids():
    prefix = 'EXVSTID-'

    i = 0
    while i < 15:
       
        i += 1
  
        executive_suite_id = f"{prefix}{i}" 
        print(executive_suite_id)
    return executive_suite_id



def presidential_suite_ids():
    prefix = 'PRSSTID-'

    i = 0
    while i < 15:
       
        i += 1
  
        presidential_suite_id = f"{prefix}{i}" 
        print(presidential_suite_id)
    return presidential_suite_id


def generate_short_uuid():
    return str(uuid.uuid4())[:10]




generate_short_uuid()
standard_room_ids()
family_room_ids()
premium_room_ids()

standard_suite_ids()
executive_suite_ids ()
presidential_suite_ids()