class Solution {
    public List<Integer> toggleLightBulbs(List<Integer> bulbs) {
        Set<Integer> set=new TreeSet<>();
        for(int b:bulbs){
            if(set.contains(b)) set.remove(b);
            else set.add(b);
        }
        return new ArrayList<>(set);
    }
}