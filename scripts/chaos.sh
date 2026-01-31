kubectl scale deploy demo-app --replicas=0
sleep 60
kubectl scale deploy demo-app --replicas=2
