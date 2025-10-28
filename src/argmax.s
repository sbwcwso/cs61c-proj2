.globl argmax

.text
# =================================================================
# FUNCTION: Given a int vector, return the index of the largest
#	element. If there are multiple, return the one
#	with the smallest index.
# Arguments:
# 	a0 (int*) is the pointer to the start of the vector
#	a1 (int)  is the # of elements in the vector
# Returns:
#	a0 (int)  is the first index of the largest element
# Exceptions:
# - If the length of the vector is less than 1,
#   this function terminates the program with error code 77.
# =================================================================
argmax:
    blez a1, error      # The length of the vector is less than 1, exit with error code 77

    li t0, 0            # t0 = 0, loop counter
    mv t1, a0           # t1 is the pointer to the current element
    lw t2, 0(t1)        # t2 is the current largest value
    li a0, 0            # a0 = 0, the first index of the largest element

loop_start:
    beq t0, a1, loop_end
    lw t3, 0(t1)
    bge t2, t3, next_element 

update_max:
    mv a0, t0
    mv t2, t3

next_element:
    addi t0, t0, 1      # increment loop counter
    addi t1, t1, 4      # move to next element
    j loop_start        # repeat loop

loop_end:
    ret

error:
    li a1, 77 
    j exit2             # exit with error code 77
