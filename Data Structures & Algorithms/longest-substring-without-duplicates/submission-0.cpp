class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        int n = s.size();
        int left = 0 , right = 0;

        int maxSize = 0;
        unordered_set<char> st;
        while(right < n){

            while(left < n && st.contains(s[right])){
                st.erase(s[left]);
                left++;
            }

            st.insert(s[right]);

            maxSize = max(maxSize, right-left+1);

            right++;
        }

        return maxSize;
    }
};
