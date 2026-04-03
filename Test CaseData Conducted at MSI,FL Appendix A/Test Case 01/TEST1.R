example1 <- read.table("CTE.csv", header=TRUE, sep=",")
attach(example1 )
kruskal.test(x~group)
library(nparcomp)
nparcomp(x ~ group, data=example1 , alternative = "two.sided")
detach(example1)




