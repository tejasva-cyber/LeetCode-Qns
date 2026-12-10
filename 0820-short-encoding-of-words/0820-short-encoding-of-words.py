class Solution(object):
    def minimumLengthEncoding(self, words):
        trie = {}
        total = 0

        for word in words:
            node = trie
            # Traverse backwards by index to avoid allocating reversed string slices
            for i in range(len(word) - 1, -1, -1):
                # Extending past a previous leaf retires its old encoded length
                if '#' in node:
                    total -= node.pop('#') + 1

                c = word[i]
                if c not in node:
                    node[c] = {}
                node = node[c]

            # Count only if this word terminates on a brand-new leaf
            if not node:
                node['#'] = len(word)
                total += len(word) + 1

        return total