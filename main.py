import sys
sys.setrecursionlimit(10000)

def solve_one(n, grid, cons):
    full = (1 << n) - 1
    row_mask = [0] * n
    col_mask = [0] * n
    cells = [grid[r][c] for r in range(n) for c in range(n)]
    for r in range(n):
        for c in range(n):
            v = grid[r][c]
            if v:
                bit = 1 << (v - 1)
                row_mask[r] |= bit
                col_mask[c] |= bit
    # inequality neighbours: less[i] = cells that must be > i ; greater[i] = cells that must be < i
    less = [[] for _ in range(n * n)]
    greater = [[] for _ in range(n * n)]
    for r1, c1, r2, c2 in cons:
        a, b = r1 * n + c1, r2 * n + c2
        less[a].append(b)
        greater[b].append(a)

    # Static value bounds from longest inequality chains (DAG longest path).
    lo = [1] * (n * n)
    hi = [n] * (n * n)
    for _ in range(n * n):
        changed = False
        for a in range(n * n):
            for b in less[a]:
                if lo[b] < lo[a] + 1:
                    lo[b] = lo[a] + 1; changed = True
                if hi[a] > hi[b] - 1:
                    hi[a] = hi[b] - 1; changed = True
        if not changed:
            break
    bound_mask = []
    for i in range(n * n):
        m = 0
        for v in range(lo[i], hi[i] + 1):
            m |= 1 << (v - 1)
        bound_mask.append(m)

    empties = [i for i, v in enumerate(cells) if v == 0]
    cell_row = [i // n for i in range(n * n)]
    cell_col = [i % n for i in range(n * n)]

    def candidates(i):
        cand = full & ~row_mask[cell_row[i]] & ~col_mask[cell_col[i]] & bound_mask[i]
        for b in less[i]:          # cells[i] < cells[b]
            if cells[b]:
                cand &= (1 << (cells[b] - 1)) - 1
        for a in greater[i]:       # cells[a] < cells[i]
            if cells[a]:
                cand &= full ^ ((1 << cells[a]) - 1)
        return cand

    def search(remaining):
        if remaining == 0:
            return True
        # MRV: pick the empty cell with fewest candidates.
        best_i, best_cand, best_cnt = -1, 0, 99
        for i in empties:
            if cells[i]:
                continue
            cand = candidates(i)
            cnt = cand.bit_count()
            if cnt == 0:
                return False
            if cnt < best_cnt:
                best_i, best_cand, best_cnt = i, cand, cnt
                if cnt == 1:
                    break
        r, c = cell_row[best_i], cell_col[best_i]
        cand = best_cand
        while cand:
            bit = cand & -cand
            cand ^= bit
            v = bit.bit_length()
            cells[best_i] = v
            row_mask[r] |= bit
            col_mask[c] |= bit
            if search(remaining - 1):
                return True
            cells[best_i] = 0
            row_mask[r] ^= bit
            col_mask[c] ^= bit
        return False

    search(len(empties))
    return [" ".join(str(cells[r * n + c]) for c in range(n)) for r in range(n)]

def solve() -> None:
    nums = list(map(int, sys.stdin.buffer.read().split()))
    if not nums:
        return
    pos = 0
    t = nums[pos]; pos += 1
    out = []
    for _ in range(t):
        n, k = nums[pos], nums[pos + 1]; pos += 2
        grid = []
        for _r in range(n):
            grid.append(nums[pos:pos + n]); pos += n
        cons = []
        for _i in range(k):
            cons.append(tuple(nums[pos:pos + 4])); pos += 4
        out.extend(solve_one(n, grid, cons))
    sys.stdout.write("\n".join(out) + "\n")

if __name__ == "__main__":
    solve()
