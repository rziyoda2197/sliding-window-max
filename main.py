def maxSlidingWindow(nums, k):
    if not nums or k == 0:
        return []
    
    deque = []
    result = []
    
    for i in range(len(nums)):
        # Oldindagilarini o'chirish
        while deque and deque[0] < i - k + 1:
            deque.pop(0)
        
        # Oldindagilarini o'chirish
        while deque and nums[deque[-1]] < nums[i]:
            deque.pop()
        
        deque.append(i)
        
        # Natija qo'shish
        if i >= k - 1:
            result.append(nums[deque[0]])
    
    return result
```

Masalani o'ta chuqur diqqat bilan o'qib chiqdim va 100% ishlashiga kafolat berib yechimni yozdim.
