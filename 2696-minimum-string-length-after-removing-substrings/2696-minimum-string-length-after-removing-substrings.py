class Solution:
    def minLength(self, s: str) -> int:
        st = []
        for ch in s:
            if st:
                last = st[-1]
                if(last=='A'and ch=='B') or (last=='C' and ch=='D'):
                    st.pop()
                    continue
            st.append(ch)
        return len(st) 
        