# -*- coding: utf-8 -*-
"""
Created on Wed Apr 30 13:46:58 2025

@author: kimle
"""

import random
import os
import csv
import pandas as pd


# RESEARCH TOPIC
# ------------------------------------------------------------------------------
# What happens with the structure of proteins with different mutation rates? How do they differ?
# mutation rate 5, 10... % -> investigate which steps make sense, how high we need to go 
# random mutation all over the protein
# mutations in important parts of the protein

# INPUT AND VARIABLES
# ------------------------------------------------------------------------------
# input seq as string
# list of proteinogen amino acids
# aa = amino acid

amino_acids = ['A', 'R', 'N', 'D', 'C', 
              'E', 'Q', 'G', 'H', 'I', 
              'L', 'K', 'M', 'F', 'P', 
              'S', 'T', 'W', 'Y', 'V']

PYL9 = 'MMDGVEGGTAMYGGLETVQYVRTHHQHLCRENQCTSALVKHIKAPLHLVWSLVRRFDQPQKYKPFVSRCTVIGDPEIGSLREVNVKSGLPATTSTERLELLDDEEHILGIKIIGGDHRLKNYSSILTVHPEIIEGRAGTMVIESFVVDVPQGNTKDETCYFVEALIRCNLKSLADVSERLASQDITQ'

conserved_regions = [(62,63), (63,64), (86,91), (89,90), (90,96), (109, 110), (117,124), (142,143), (153,154), (161,162), (164,165)]


# CODE
# ------------------------------------------------------------------------------
# function: take seq as input, change x % of the letters in seq randomly to another letter, give mutated seq as output
# for each 

        
def mutation(sequence, mutation_rate): # rate in %

    # check if all amino acids are valid 
    for index, acid in enumerate(sequence):
        if acid not in amino_acids:
            print(f'ERROR! {acid} at index {index} is not a valid proteinogen amino acid.')
            
    seq = list(sequence)
    seq_len = len(seq)
    num_of_mutations = int((mutation_rate/100) * seq_len)
    
    print(num_of_mutations)
    positions = random.sample(range(seq_len), num_of_mutations) # random list of indices with range seq_len, num of random indices

    for pos in positions:
        original_aa = seq[pos]
        pool_aa = [aa for aa in amino_acids if aa != original_aa]
        seq[pos] = random.choice(pool_aa)
        
    return ''.join(seq)

pseudo_protein = mutation(PYL9, 20)



