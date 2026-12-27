class Solution {
public:
    int m;
    int n;
    void checkLand(vector<vector<char>>& grid, int i, int j){
        if(i < 0 || i >= m || j < 0 || j >= n || grid[i][j] != '1'){
            return;
        }

        grid[i][j] = '$';

        checkLand(grid, i+1, j);
        checkLand(grid, i-1, j);
        checkLand(grid, i, j+1);
        checkLand(grid, i, j-1);
    }
    int numIslands(vector<vector<char>>& grid) {
       m = grid.size(); 
       n = grid[0].size();

       int isLand = 0;

       for(int i = 0 ; i < m ; i++){
            for(int j = 0 ; j < n ; j++){
                if(grid[i][j] == '1'){
                    isLand++;
                    checkLand(grid, i, j);
                }
            }
       } 
       return isLand;
    }
};
