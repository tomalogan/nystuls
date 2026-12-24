#!/usr/bin/python
from utils import * 
import string
import argparse
import logging
import random
import textwrap

def consolidate(items):
    types = []
    cnts = []
    for value in items:
        if not value in types:
            types.append(value)
            cnts.append(1)
        else:
            cnts[types.index(value)] = cnts[types.index(value)] + 1
    type_count_list = sorted(zip(types, cnts))
    gems = []
    for item in type_count_list:
        gem = {}
        gem['count'] = item[1]
        gem['value'] = item[0] 
        gems.append(gem)
    return (gems)
        
def get_jewelry(cnt):
    jewelry_list = []
    total = 0
    for x in range(cnt):

        # Set base class for this piece of jewelry
        roll = random.randrange(1, 100)
        if roll <= 10:
            base = 0
        elif roll <= 20:
            base = 1
        elif roll <= 40:
            base = 2
        elif roll <= 50:
            base = 3
        elif roll <= 70:
            base = 4
        elif roll <= 90:
            base = 5
        else:
            base = 6

        # Check for workmanship increases
        done = False
        value = 0
        while not done:
            roll = random.randrange(1, 10)
            if roll == 1:
                if base == 6:
                    done = True
                    value = 12000
                else:
                    base = base + 1
            else:
                done = True

        # Set the base value
        if value == 0:
            if base == 0:
                value = random.randrange(1, 10) * 100
            elif base == 1:
                value = random.randrange(2, 12) * 100
            elif base == 2:
                value = random.randrange(3, 18) * 100
            elif base == 3:
                value = random.randrange(5, 30) * 100
            elif base == 4:
                value = random.randrange(1, 6) * 1000
            elif base == 5:
                value = random.randrange(2, 8) * 1000
            else:
                value = random.randrange(2, 12) * 1000

        # Check for exceptional stones
        if base >= 4:
            roll = random.randrange(1, 8)
            adder = 0
            if roll == 1:
                adder = 5000
                while adder < 640000:
                    roll = random.randrange(1, 6)
                    if roll > 1:
                        break
                    else:
                        adder = adder * 2
            value = value + adder

        jewelry_list.append(value)
        total = total + value

    sorted_list = consolidate(jewelry_list)
    return (sorted_list, total)



if __name__ == '__main__':
                    
    parser = argparse.ArgumentParser(description="jewelry value generator")
                
    parser.add_argument("count", type=int, help="number of jewelryto appraise")
    parser.add_argument("-l", "--logging", help="Logging level", default="INFO")
    args = parser.parse_args() 
                
    loglevel = args.logging
    numeric_level = getattr(logging, loglevel.upper(), None)
    if not isinstance(numeric_level, int): 
        raise ValueError('Invalid log level: %s' % loglevel)
    logFile = "gems.log"
    logging.basicConfig(filename=logFile, format='%(asctime)s - %(levelname)s - %(message)s',
                        datefmt='%m/%d/%Y %I:%M:%S %p', level=numeric_level)
    logging.getLogger().addHandler(logging.StreamHandler())
    
    list,total_value=get_jewelry(args.count)
    logging.info("Jewelry list {}".format(list))
    logging.info("Total Jewelry Value {}".format(total_value))
  
