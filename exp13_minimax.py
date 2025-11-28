def minimax(depth, idx, is_max, scores, h):
    if depth == h: return scores[idx]
    
    if is_max:
        return max(minimax(depth+1, idx*2, False, scores, h),
                   minimax(depth+1, idx*2+1, False, scores, h))
    else:
        return min(minimax(depth+1, idx*2, True, scores, h),
                   minimax(depth+1, idx*2+1, True, scores, h))

scores = [3, 5, 2, 9, 12, 5, 23, 23]
import math
h = int(math.log(len(scores), 2))
print("Optimal value:", minimax(0, 0, True, scores, h))
