class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
            stack = []
            n=len(heights)
            prev_smaller=[-1] * n
            next_smaller=[n] * n
 

            for i in range(n):
                while stack and heights[stack[-1]] >= heights[i]:
                    stack.pop()
                if stack:
                    prev_smaller[i]=stack[-1]
                stack.append(i)
            
            stack =[]
            for i in range(n-1,-1,-1):
                while stack and heights[stack[-1]] >= heights[i]:
                    stack.pop()
                if stack:
                    next_smaller[i]=stack[-1]
                stack.append(i)
            area=0
            for i in range(n):
                height=heights[i]
                width=next_smaller[i]-prev_smaller[i]-1
                area=max(area,height*width)
            return area

        