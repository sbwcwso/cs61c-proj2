.globl write_matrix

.text
# ==============================================================================
# FUNCTION: Writes a matrix of integers into a binary file
# FILE FORMAT:
#   The first 8 bytes of the file will be two 4 byte ints representing the
#   numbers of rows and columns respectively. Every 4 bytes thereafter is an
#   element of the matrix in row-major order.
# Arguments:
#   a0 (char*) is the pointer to string representing the filename
#   a1 (int*)  is the pointer to the start of the matrix in memory
#   a2 (int)   is the number of rows in the matrix
#   a3 (int)   is the number of columns in the matrix
# Returns:
#   None
# Exceptions:
# - If you receive an fopen error or eof,
#   this function terminates the program with error code 93.
# - If you receive an fwrite error or eof,
#   this function terminates the progr28 with error code 94.
# - If you receive an fclose error or eof,
#   this function terminates the program with error code 95.
# ==============================================================================
write_matrix:

    # Prologue

    addi sp, sp, -24        # The rows at 16(sp), the columns at 20(sp)
    sw ra, 0(sp)
    sw s0, 4(sp)            # s0 is the file descriptor
    sw s1, 8(sp)            # s1 is the pointer to the matrix
    sw s2, 12(sp)           # s2 is the number of items in the matrix

    mv s1, a1

    sw a2, 16(sp)
    sw a3, 20(sp)
    mul s2, a2, a3

    # open file
    mv a1, a0
    li a2, 1
    jal fopen
    blt a0, x0, error_fopen
    mv s0, a0

    # write rows and columns
    mv a1, s0
    addi a2, sp, 16
    li a3, 2
    li a4, 4
    jal fwrite
    li a3, 2
    bne a0, a3, error_fwrite
    
    # wrtie matrix
    mv a1, s0
    mv a2, s1
    mv a3, s2
    li a4, 4
    jal fwrite
    bne a0, s2, error_fwrite

    # close file
    mv a1, s0
    jal fclose
    bne a0, x0, error_fclose


    # Epilogue
    lw ra, 0(sp)
    lw s0, 4(sp)   
    lw s1, 8(sp)   
    lw s2, 12(sp)   

    addi sp, sp, 24

    ret

error_fopen:
    li a1, 93
    j exit2

error_fwrite:
    li a1, 94
    j exit2

error_fclose:
    li a1, 95
    j exit2
