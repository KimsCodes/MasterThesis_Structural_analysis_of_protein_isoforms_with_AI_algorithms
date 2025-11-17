# -*- coding: utf-8 -*-
"""
Created on Wed Jun 11 16:54:45 2025

@author: kimle
"""

# HELLO THERE! 

# With this code you can check, weather a SNP leads to a different amino acid
# or not (synonymous or non-synonymous). 

# Let's say you have the following sequence: CTCAAG. The T is your SNP and the 
# wildtype base is A. So the wildtype sequence would be: CACAAG.
# Let's find out, weather or not the SNP leads to a synonymous amino acids.

# TO DO SO, YOU NEED TO SCROLL TO THE END OF THE CODE.




# GENETIC INFORMATION
# ----------------------------------------------------------------------------
genetic_code = {
    # Alanin (A)
    'GCT': 'A', 'GCC': 'A', 'GCA': 'A', 'GCG': 'A',

    # Arginin (R)
    'CGT': 'R', 'CGC': 'R', 'CGA': 'R', 'CGG': 'R',
    'AGA': 'R', 'AGG': 'R',

    # Asparagin (N)
    'AAT': 'N', 'AAC': 'N',

    # Asparaginsäure (D)
    'GAT': 'D', 'GAC': 'D',

    # Cystein (C)
    'TGT': 'C', 'TGC': 'C',

    # Glutamin (Q)
    'CAA': 'Q', 'CAG': 'Q',

    # Glutaminsäure (E)
    'GAA': 'E', 'GAG': 'E',

    # Glycin (G)
    'GGT': 'G', 'GGC': 'G', 'GGA': 'G', 'GGG': 'G',

    # Histidin (H)
    'CAT': 'H', 'CAC': 'H',

    # Isoleucin (I)
    'ATT': 'I', 'ATC': 'I', 'ATA': 'I',

    # Leucin (L)
    'TTA': 'L', 'TTG': 'L', 'CTT': 'L', 'CTC': 'L', 'CTA': 'L', 'CTG': 'L',

    # Lysin (K)
    'AAA': 'K', 'AAG': 'K',

    # Methionin (M, Startcodon)
    'ATG': 'M',

    # Phenylalanin (F)
    'TTT': 'F', 'TTC': 'F',

    # Prolin (P)
    'CCT': 'P', 'CCC': 'P', 'CCA': 'P', 'CCG': 'P',

    # Serin (S)
    'TCT': 'S', 'TCC': 'S', 'TCA': 'S', 'TCG': 'S', 'AGT': 'S', 'AGC': 'S',

    # Threonin (T)
    'ACT': 'T', 'ACC': 'T', 'ACA': 'T', 'ACG': 'T',

    # Tryptophan (W)
    'TGG': 'W',

    # Tyrosin (Y)
    'TAT': 'Y', 'TAC': 'Y',

    # Valin (V)
    'GTT': 'V', 'GTC': 'V', 'GTA': 'V', 'GTG': 'V',

    # Stop-Codons (*)
    'TAA': '*', 'TAG': '*', 'TGA': '*'
}

# FUNCTIONS
# ----------------------------------------------------------------------------

def getStack(sequence, base_position):
    
    # VARIABLES
    stack = [] # base triplett = stack
    base = sequence[base_position]

    # base position in stack
    pre_base_len = base_position
    stack_pos = pre_base_len % 3
    
    # check if base is last in the row
    seq_len = len(sequence)
    
    if seq_len % 3 != 0 and seq_len - base_position <= 2:
        raise ValueError('BASE AT THE END OF THE SEQUENCE! Does not built a complete stack.')
    

    # stack 
    if stack_pos == 0:
        stack.append(sequence[base_position])
        stack.append(sequence[base_position + 1])
        stack.append(sequence[base_position + 2])
        
    elif stack_pos == 1: 
        stack.append(sequence[base_position - 1])
        stack.append(sequence[base_position])
        stack.append(sequence[base_position + 1])
        
    elif stack_pos == 2:
        stack.append(sequence[base_position - 2])
        stack.append(sequence[base_position - 1])
        stack.append(sequence[base_position])
        
        
    stack = ''.join(stack) # convert list to string  
    
    print(f'Your stack: {stack}\n')
    
    return stack

def synonymousOrNot(genetic_code, snp_stack, original_stack):
    
    
    # get amino acid after SNP
    snp_aa = genetic_code.get(snp_stack, "?")
    
    original_aa = genetic_code.get(original_stack, "?")
    
    if snp_aa != original_aa:
        print(f'NON-SYNONYMOUS\nSNP      stack & amino acid: {snp_stack} & {snp_aa} \nORIGINAL stack & amino acid: {original_stack} & {original_aa}\n')
        
    elif snp_aa == original_aa:
        print(f'SYNONYMOUS\nSNP      stack & amino acid: {snp_stack} & {snp_aa} \nORIGINAL stack & amino acid: {original_stack} & {original_aa}\n')
    
    else:
        print('UNKNOWN ERROR!')
    
    return snp_aa, original_aa


# ----------------------------------------------------------------------------
# ----------------------------------------------------------------------------    
# ---------------------------------------------------------------------------- 
# EXECUTION
# ----------------------------------------------------------------------------
# ----------------------------------------------------------------------------
# ----------------------------------------------------------------------------

# Replace the CTCAAG with your sequence or use the given sequence as a demo.
sequence = 'CTCAAG'

# Replace the 1 with the position of your base of interest. 
# In the demo case, the T in CTCAAG is at position 1. In the coding world we start counting at 0.
stack = getStack(sequence, 1)

# Replace the CAC with the wildtype base triplett of interest.
# In the demo it is CAC, because A is the wildtype base and was exchanged by T as the SNP.
synonymousOrNot(genetic_code, stack, 'CAC')

# The code works correctly, when you see the following output for the demo.

# Your stack: CTC

#NON-SYNONYMOUS
#SNP      stack & amino acid: CTC & L 
#ORIGINAL stack & amino acid: CAC & H
