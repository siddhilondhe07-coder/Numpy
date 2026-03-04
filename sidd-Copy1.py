
# coding: utf-8

# In[1]:


import numpy as p
a1=[2,-1,5,4]
d=p.array(a1)
print(d.reshape(3,2))


# In[2]:


import numpy as p
a1=[2,-1,5,4]
d=p.array(a1)
print(d.reshape(-2,1))


# In[3]:


import numpy as p
a1=[2,-1,5,4]
d=p.array(a1)
print(d.reshape(2,0))


# In[4]:


import numpy as p
a1=[2,-1,5,4]
d=p.array(a1)
print(d.reshape(-2,-1))


# In[5]:


import numpy as p
a1=[2,-1,5,4]
d=p.array(a1)
print(d.reshape(0,-2))


# In[11]:


import numpy
p=numpy.array([[1,2],[3,4],[5,6]])
q=numpy.array([[7,8],[9,10],[11,12]])
s=numpy.concatenate((p,q),axis=1)
print(s)


# In[13]:


t=numpy.array([[13,14],[15,16],[17,18]])
s1=numpy.concatenate((p,q,t),axis=1)
print(s1)


# In[14]:


a=numpy.array([1,2,3])
b=numpy.array([4,5,6,7])
c=numpy.concatenate((a,b))
print(c)


# In[18]:


t1=numpy.array([[19,20],[21,22]])
t2=numpy.concatenate((t,t1),axis=1)
print(t2)


# In[19]:


t1=numpy.array([[19,20],[21,22]])
t2=numpy.concatenate((t,t1),axis=0)
print(t2)


# In[20]:


import numpy as np
a=np.array([1,2,3,4,5,6])
b1=numpy.array_split(a)
print(b1)


# In[21]:


import numpy as np
a=np.array([1,2,3,4,5,6])
b1=numpy.array_split(a,0)
print(b1)


# In[22]:


import numpy as np
a=np.array([1,2,3,4,5,6])
b1=numpy.array_split(a,-2)
print(b1)


# In[23]:


import numpy as np
a=np.array([1,2,3,4,5,6])
b1=numpy.array_split(a,20)
print(b1)


# In[25]:


import numpy
a=numpy.array([5,2,4,9])
b=numpy.array([19,29,100,7])
e1=numpy.stack((a,b),axis=1)
print(e1)

