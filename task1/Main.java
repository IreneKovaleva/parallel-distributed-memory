package task1;

public class Main {
    public static void main(String[] args) throws Exception {
        int accounts = 10;
        int threads = 1000;
        int transfersPerThread = 1000;

        runScenario("Race Condition (BAD)", new RaceConditionBad(), accounts, threads, transfersPerThread);
        runScenario("Race Condition (FIXED)", new RaceConditionFixed(), accounts, threads, transfersPerThread);
        runScenario("Deadlock (BAD)", new DeadlockBad(), accounts, threads, transfersPerThread);
        runScenario("Deadlock (FIXED)", new DeadlockFixed(), accounts, threads, transfersPerThread);
    }

    private static void runScenario(String name, Scenario scenario, int accounts, int threads, int transfers)
            throws Exception {
        Bank bank = new Bank(accounts);
        long totalBefore = bank.totalBalance();

        long start = System.currentTimeMillis();
        scenario.run(bank, threads, transfers);
        long duration = System.currentTimeMillis() - start;

        long totalAfter = bank.totalBalance();
        System.out.printf("%-25s | before=%d | after=%d | match=%s | time=%d ms%n",
                name, totalBefore, totalAfter, totalBefore == totalAfter, duration);
    }
}
