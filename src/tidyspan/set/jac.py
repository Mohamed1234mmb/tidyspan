import numpy as np
from tidyspan.set.union import union_intervals

def jac(l, m, decimals=None):
    l_arr = np.asarray(l, dtype=float).reshape(-1, 2)
    m_arr = np.asarray(m, dtype=float).reshape(-1, 2)

    a_s, a_e = union_intervals(l_arr)
    b_s, b_e = union_intervals(m_arr)
    u_s, u_e = union_intervals(np.vstack([l_arr, m_arr]))

    len_a = float(np.sum(a_e - a_s))
    len_b = float(np.sum(b_e - b_s))
    len_u = float(np.sum(u_e - u_s))

    if len_u == 0:
        return 0.0

    len_i = len_a + len_b - len_u
    j = len_i / len_u

    if decimals is None:
        return float(j)

    return round(float(j), int(decimals))