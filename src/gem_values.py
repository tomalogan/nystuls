#!/usr/bin/python
from utils import * 
import string
import argparse
import logging
import random
import textwrap


base_value = [0.05, 0.25, 0.5, 1, 5, 10, 50, 100, 500, 1000, 5000, 10000, 25000, 50000, 100000, 250000, 500000, 1000000]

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
        gem['value'] = int(item[0])
        gems.append(gem)
    return (gems)



def get_gems(cnt):
    total = 0
    gem_list = []
     
    for x in range(cnt):
        pct = random.randrange(1, 100)
        if pct <= 25:
            first_base = 5
        elif pct <= 50:
            first_base = 6
        elif pct <= 70:
            first_base = 7
        elif pct <= 90:
            first_base = 8
        elif pct <= 99:
            first_base = 9
        else:
            first_base = 10
        base = first_base 
        roll = random.randrange(1, 10)
        done = False
        while not done:
            if roll == 1:
                if base - first_base < 7:
                    base = base + 1
                    roll = random.randrange(1, 8)
                else:
                    value = base_value[base]
                    done = True
            elif roll == 2:
                value = base_value[base] * 2
                done = True
            elif roll == 3:
                value = base_value[base] * (1 + random.randrange(1, 6) / 10)
                done = True
            elif roll >= 4 and roll <= 8:
                value = base_value[base]
                done = True
            elif roll == 9:
                value = base_value[base] * (1 - random.randrange(1, 4) / 10)
                done = True
            else:
                if first_base - base < 5:
                    base = base - 1
                    roll = random.randrange(2, 10)
                else:
                    value = base_value[base]
                    done = True

        total = total + value
        gem_list.append(value)

    sorted_list = consolidate(gem_list)
    return (sorted_list, total)

if __name__ == '__main__':
                    
    parser = argparse.ArgumentParser(description="gem value generator")
                
    parser.add_argument("count", type=int, help="number of gems to appraise")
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
    
    list,total_value=get_gems(args.count)
    logging.info("Gem list {}".format(list))
    logging.info("Total Gem Value {}".format(total_value))
  
