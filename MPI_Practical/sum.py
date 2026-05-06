from mpi4py import MPI
import numpy as np

comm = MPI.COMM_WORLD
rank = comm.rank

send_buf = []

if rank == 0:
    arr = np.array([12, 21241, 5131, 1612251, 161, 6, 161, 1613, 161363, 12616, 367, 8363])
    arr.shape = (3, 4)   # 3 processes × 4 elements each
    send_buf = arr

# Scatter: send 4 elements to each of 3 processes
v = comm.scatter(send_buf, root=0)

# Each process computes its local sum
print("Local sum at rank {0}: {1}".format(comm.rank, np.sum(v)))

# Reduce: collect all local sums at rank 0
recvbuf = comm.reduce(v, root=0)

if comm.rank == 0:
    global_sum = np.sum(recvbuf)
    print("Global sum: " + str(global_sum))
