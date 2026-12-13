class Solution(object):
    def findSecretWord(self, words, master):
        n = len(words)
        if n == 0:
            return

        # 1. Precompute the symmetric N x N Hamming-match matrix once as raw bytes
        sim = [bytearray(n) for _ in range(n)]
        for i in range(n):
            row_i = sim[i]
            row_i[i] = 6
            a0, a1, a2, a3, a4, a5 = words[i]
            for j in range(i + 1, n):
                wj = words[j]
                m = (
                    (a0 == wj[0]) + (a1 == wj[1]) + (a2 == wj[2])
                    + (a3 == wj[3]) + (a4 == wj[4]) + (a5 == wj[5])
                )
                row_i[j] = m
                sim[j][i] = m

        candidates = list(range(n))
        in_cand = bytearray([1]) * n

        # 2. Continue until hit or exhaustion (never quits early when budget exceeds 10)
        while candidates:
            cand_len = len(candidates)
            if cand_len <= 2:
                guess_idx = candidates[0]
            else:
                best_idx = candidates[0]
                best_max = cand_len + 1
                best_sq = cand_len * cand_len + 1
                best_penalty = 2

                # Scan the full pool to unlock Knuth-style out-of-candidate probes
                for i in range(n):
                    row_i = sim[i]
                    buckets = [0, 0, 0, 0, 0, 0, 0]
                    worst = 0
                    pruned = False

                    for j in candidates:
                        cnt = buckets[row_i[j]] + 1
                        buckets[row_i[j]] = cnt
                        if cnt > worst:
                            if cnt > best_max:
                                pruned = True
                                break
                            worst = cnt

                    if pruned:
                        continue

                    # Secondary key: sum of squares minimizes expected next candidate count
                    sq = (
                        buckets[0] * buckets[0] + buckets[1] * buckets[1]
                        + buckets[2] * buckets[2] + buckets[3] * buckets[3]
                        + buckets[4] * buckets[4] + buckets[5] * buckets[5]
                        + buckets[6] * buckets[6]
                    )
                    # Tertiary key: prefer active candidates so an exact hit exits immediately
                    penalty = 0 if in_cand[i] else 1

                    if worst < best_max or (
                        worst == best_max
                        and (sq < best_sq or (sq == best_sq and penalty < best_penalty))
                    ):
                        best_max = worst
                        best_sq = sq
                        best_penalty = penalty
                        best_idx = i

                guess_idx = best_idx

            score = master.guess(words[guess_idx])
            if score == 6 or score < 0 or score > 6:
                return

            row_g = sim[guess_idx]
            next_cands = []
            for idx in candidates:
                if row_g[idx] == score:
                    next_cands.append(idx)
                else:
                    in_cand[idx] = 0
            candidates = next_cands