# 1 Quick Sort Trace
def quick_sort_trace(arr):
    pivots = []
    def qs(a,l,r):
        if l<r:
            p = part(a,l,r)
            pivots.append(a[p])
            qs(a,l,p-1)
            qs(a,p+1,r)
    def part(a,l,r):
        x=a[r];i=l-1
        for j in range(l,r):
            if a[j]<x:
                i+=1;a[i],a[j]=a[j],a[i]
        a[i+1],a[r]=a[r],a[i+1]
        return i+1
    qs(arr,0,len(arr)-1)
    return pivots

# 2 Bottom-Up Heap Construction (Max Heap)
def build_max_heap(arr):
    def heapify(a,n,i):
        m=i
        l=2*i+1
        r=2*i+2
        if l<n and a[l]>a[m]: m=l
        if r<n and a[r]>a[m]: m=r
        if m!=i:
            a[i],a[m]=a[m],a[i]
            heapify(a,n,m)
    n=len(arr)
    states=[]
    for i in range(n//2-1,-1,-1):
        heapify(arr,n,i)
        states.append(arr[:])
    return states

# 3 Compare Merge Sort & Quick Sort
def complexities():
    return {
        "merge_sort":{"best":"n log n","avg":"n log n","worst":"n log n","space":"n"},
        "quick_sort":{"best":"n log n","avg":"n log n","worst":"n^2","space":"log n"}
    }

# 4 Hybrid Merge + Insertion Sort
def hybrid_merge_sort(arr,k=16):
    def insertion(a,l,r):
        for i in range(l+1,r+1):
            x=a[i];j=i-1
            while j>=l and a[j]>x:
                a[j+1]=a[j];j-=1
            a[j+1]=x
    def merge(a,l,m,r):
        L=a[l:m+1];R=a[m+1:r+1]
        i=j=0;k=l
        while i<len(L) and j<len(R):
            if L[i]<R[j]: a[k]=L[i];i+=1
            else: a[k]=R[j];j+=1
            k+=1
        while i<len(L): a[k]=L[i];i+=1;k+=1
        while j<len(R): a[k]=R[j];j+=1;k+=1
    def ms(a,l,r):
        if r-l+1<=k:
            insertion(a,l,r)
            return
        m=(l+r)//2
        ms(a,l,m)
        ms(a,m+1,r)
        merge(a,l,m,r)
    ms(arr,0,len(arr)-1)
    return arr

# 5 Merge Sort Linked List
class Node:
    def __init__(self,v): self.val=v; self.next=None

def merge_sort_linked_list(head):
    if not head or not head.next: return head
    def mid(h):
        s=h;f=h.next
        while f and f.next:
            s=s.next;f=f.next.next
        return s
    def merge(a,b):
        d=Node(0);t=d
        while a and b:
            if a.val<b.val: t.next=a;a=a.next
            else: t.next=b;b=b.next
            t=t.next
        t.next=a if a else b
        return d.next
    m=mid(head)
    r=m.next; m.next=None
    left=merge_sort_linked_list(head)
    right=merge_sort_linked_list(r)
    return merge(left,right)

# 6 Insertion Sort Nearly Sorted Performance
def insertion_sort_cost(arr):
    cnt=0
    for i in range(1,len(arr)):
        x=arr[i];j=i-1
        while j>=0 and arr[j]>x:
            arr[j+1]=arr[j];j-=1;cnt+=1
        arr[j+1]=x
    return cnt

# 7 Sorting with Many Duplicates (Counting Sort)
def sort_duplicates(arr):
    m=max(arr)
    c=[0]*(m+1)
    for x in arr: c[x]+=1
    res=[]
    for i in range(len(c)):
        res+= [i]*c[i]
    return res

# 8 Modified Merge Sort (Iterative)
def iterative_merge_sort(arr):
    n=len(arr)
    size=1
    def merge(a,l,m,r):
        L=a[l:m+1];R=a[m+1:r+1]
        i=j=0;k=l
        while i<len(L) and j<len(R):
            if L[i]<R[j]: a[k]=L[i];i+=1
            else: a[k]=R[j];j+=1
            k+=1
        while i<len(L): a[k]=L[i];i+=1;k+=1
        while j<len(R): a[k]=R[j];j+=1;k+=1
    while size<n:
        for i in range(0,n,2*size):
            l=i; m=min(i+size-1,n-1); r=min(i+2*size-1,n-1)
            if m<r: merge(arr,l,m,r)
        size*=2
    return arr

# 9 Hashing
def hashing(keys):
    return {k: k%10 for k in keys}

# 10 Binary Search Trace
def binary_search_trace(arr,x):
    l,r=0,len(arr)-1
    steps=[]
    while l<=r:
        m=(l+r)//2
        steps.append(arr[m])
        if arr[m]==x: return steps
        elif arr[m]<x: l=m+1
        else: r=m-1
    return steps

# 11 Quickselect 3rd smallest
def quickselect(arr,k):
    def part(a,l,r):
        x=a[r];i=l
        for j in range(l,r):
            if a[j]<=x:
                a[i],a[j]=a[j],a[i];i+=1
        a[i],a[r]=a[r],a[i]
        return i
    l,r=0,len(arr)-1
    while True:
        p=part(arr,l,r)
        if p==k-1: return arr[p]
        elif p<k-1: l=p+1
        else: r=p-1

# 12 Sequential Search
def seq_search(arr,x):
    c=0
    for i in range(arr.len):
        c+=1
        if arr[i]==x: return i,c
    return -1,c

# 13 Selection Sort with swap count
def selection_sort(arr):
    swaps=0
    for i in range(len(arr)):
        m=i
        for j in range(i+1,len(arr)):
            if arr[j]<arr[m]: m=j
        if m!=i:
            arr[i],arr[m]=arr[m],arr[i]
            swaps+=1
    return arr,swaps

# 14 Binary Search complexities
def bs_complexities():
    return {"average":"log n","worst":"log n"}

# 15 Optimized Sequential Search
def optimized_search(arr,x):
    for i in range(len(arr)):
        if arr[i]==x: return i
    return -1

# --------------------
# Example calls
# --------------------

print(quick_sort_trace([34,7,23,32,5,62]))
print(build_max_heap([20,15,30,5,10]))
print(complexities())
print(hybrid_merge_sort([5,2,8,1,3],3))
n1=Node(4);n2=Node(2);n3=Node(1);n4=Node(3)
n1.next=n2;n2.next=n3;n3.next=n4
h=merge_sort_linked_list(n1);a=[]
while h:a.append(h.val);h=h.next
print(a)
print(insertion_sort_cost([1,2,3,5,4]))
print(sort_duplicates([4,2,2,8,3,3,1]))
print(iterative_merge_sort([5,3,1,4,2]))
print(hashing([53,21,87,44]))
print(binary_search_trace([2,5,8,13,17,19],13))
print(quickselect([11,5,8,9,3,10],3))
print(selection_sort([14,7,9,3,12]))
print(optimized_search([4,2,9,5,7,1],7))
