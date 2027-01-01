class Employee{
    private String name = "vignesh";

    //geter
    public String getName() {
        return name;
    }

    //setter
    public void setName(String newName){
        name = newName;
    }
}

class Main {
    public static void main(String[] args) {
        Employee e = new Employee();
        e.setName("dinesh");
        System.out.println(e.getName());
    }
}
