class Solution {
public:
    int maxArea(vector<int>& heights) {
        int n = heights.size();

        int maxWater = 0;

        int l = 0 , r = n-1;

        while(l <= r){
            int wt = r - l;
            int ht = min(heights[l], heights[r]);

            int currWater = wt * ht;

            maxWater = max(maxWater, currWater);

            heights[l] < heights[r] ? l++ : r--;
        }

        return maxWater;
    }
};
