Python 3.12.3 (tags/v3.12.3:f6650f9, Apr  9 2024, 14:05:25) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> Reverse integer:
... class Solution:
...     def reverse(self, x: int) -> int:
...         INT_MAX = 2**31 - 1
...         INT_MIN = -2**31
... 
...         negative = x < 0
...         x = abs(x)
...         rev = 0
... 
...         while x != 0:
...             pop = x % 10
...             x //= 10
... 
...             # Check for overflow
...             if rev > (INT_MAX - pop) // 10:
...                 return 0
... 
...             rev = rev * 10 + pop
... 
...         return -rev if negative else revss
...         merge to shorted list:
...  class Solution:
...     def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
...         dummy = ListNode(0)
...         curr = dummy
... 
...         while list1 and list2:
...             if list1.val < list2.val:
...                 curr.next = list1
...                 list1 = list1.next
...             else:
...                 curr.next = list2
...                 list2 = list2.next
...             curr = curr.next
... 
        # Attach remaining nodes (only one of list1 or list2 will be non-empty)
        curr.next = list1 if list1 else list2

        return dummy.next
add two numbers:
   class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        curr = dummy
        carry = 0

        while l1 or l2 or carry:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            total = val1 + val2 + carry
            carry = total // 10

            curr.next = ListNode(total % 10)
            curr = curr.next

            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

        return dummy.next
Roman to integer:
class Solution:
    def romanToInt(self, s: str) -> int:
        # Define Roman numeral values
        values = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }

        total = 0
        prev_value = 0

        # Traverse from right to left
        for char in reversed(s):
            value = values[char]
            if value < prev_value:
                total -= value  # Subtract if smaller value comes before larger
            else:
                total += value
            prev_value = value

        return total
 3sum:       
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()  # Sort the array first

        for i in range(len(nums)):
            # Skip duplicate elements for the first number
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left, right = i + 1, len(nums) - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    res.append([nums[i], nums[left], nums[right]])
                    left += 1
                    right -= 1
                    # Skip duplicates for left and right
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

        return res 
integer to roman:
class Solution:
    def intToRoman(self, num: int) -> str:
        # Define mappings of Roman numerals
        values = [
            1000, 900, 500, 400,
            100, 90, 50, 40,
            10, 9, 5, 4, 1
        ]
        symbols = [
            "M", "CM", "D", "CD",
            "C", "XC", "L", "XL",
            "X", "IX", "V", "IV", "I"
        ]

        roman = ""
        for i in range(len(values)):
            while num >= values[i]:
                num -= values[i]
                roman += symbols[i]
        return roman
 divide two numbers:
class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        # Handle overflow case
        if dividend == -2**31 and divisor == -1:
            return 2**31 - 1

        # Determine the sign of the result
        negative = (dividend < 0) != (divisor < 0)

        # Work with positive values
        dividend, divisor = abs(dividend), abs(divisor)

        quotient = 0
        while dividend >= divisor:
            temp, multiple = divisor, 1
            while dividend >= (temp << 1):
                temp <<= 1
                multiple <<= 1
            dividend -= temp
            quotient += multiple

        # Apply sign
        if negative:
            quotient = -quotient

        # Clamp to 32-bit integer range
        return max(min(quotient, 2**31 - 1), -2**31)
longest common prefix:
class Solution(object):
    def longestCommonPrefix(self, strs):
        if not strs:
            return ""
    
        prefix = strs[0]
        for s in strs[1:]:
        # Compare prefix with each string and update the prefix
            while not s.startswith(prefix):
                prefix = prefix[:-1]
                if not prefix:
                    return ""
        return prefix
palindrome:
class Solution(object):
    def isPalindrome(self, x):
    
        temp=x
        rev=0
        while temp>0:
            rem=temp%10
            rev=(rev*10)+rem
            temp=temp//10
        if x==rev:
            p=True
            print("true")
        else:
            p=False
            print("false") 
        return p
 valid parentheses:
class Solution(object):
    def isValid(self,s):
        stack = []
        pairs = {')':'(', '}':'{', ']':'['}
        for c in s:
            if c in pairs:
                if not stack or stack.pop() != pairs[c]:
                    return False
            else:
                stack.append(c)
        return not stack
two sum:
class Solution(object):
    def twoSum(self, nums, target):
        le = len(nums)
        for i in range(le):
            for j in range(i + 1, le):
                if nums[i] + nums[j] == target:
                    return [i, j]
        return []
running sum of 1d array:
class Solution {
    int n;
    public int[] runningSum(int[] nums) {
        int sum=0;
		int running_arr[]=new int[nums.length];
		for(int i=0;i<nums.length;i++)
		{
			sum+=nums[i];
			running_arr[i]=sum;
		}
		
        return running_arr;
        
}
public static void main(String args[])
{
    Scanner sc=new Scanner(System.in);
		System.out.println("Enter n value");
		int n=sc.nextInt();
		int arr[]=new int[n];
        System.out.println("Enter elements into array: ");
		for(int i=0;i<n;i++)
		{
			arr[i]=sc.nextInt();
		}
        int arrr[]=new int[n];
        Solution s=new Solution();
        arrr=s.runningSum(arr);
        for(int i=0;i<n;i++)
		{
			System.out.print(" "+arrr[i]);
		}
}
}
Richest customer wealth:
class Solution {
    public int maximumWealth(int[][] accounts) {
        int maxWealth=0;
        for(int i=0;i<accounts.length;i++)
        {
        	int current_wealth=0;
            for(int j=0;j<accounts[i].length;j++)
            {
                current_wealth+=accounts[i][j];
            }
            if(current_wealth>maxWealth)
            {
                maxWealth=current_wealth;
            }
        }
        return maxWealth;  
    }
}
public class Richest_Customer_Wealth{
    public static void main(String args[]){
    	Scanner sc=new Scanner(System.in);
    	System.out.println("Enter m value");
    	int m=sc.nextInt();
    	System.out.println("Enter n value");
    	int n=sc.nextInt();
        int[][] accounts=new int[m][n];
        for(int i=0;i<m;i++)
        {
        	for(int j=0;j<n;j++)
        	{
        		accounts[i][j]=sc.nextInt();
        	}
        }
        Solution obj=new Solution();
        int mw=obj.maximumWealth(accounts);
        System.out.println("Maximum Wealth: "+mw);
        
    }
}


