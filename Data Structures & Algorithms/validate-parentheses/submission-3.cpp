class Solution {
public:
    bool isValid(string s) {
        stack<char> m;

        for(char c : s){
            if(c == '[' || c == '{' || c == '('){
                m.push(c);
            }else{
                if(m.empty()) return false;

                char top = m.top();
                m.pop();

                if((c == ')' && top != '(') || (c == '}' && top != '{') ||                  (c == ']' && top != '[')) return false;
            }
        }
        return m.empty();
    }
};
