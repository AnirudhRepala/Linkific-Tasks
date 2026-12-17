package tests;

import org.testng.annotations.Test;
import base.BaseTest;
import pages.LoginPage;
import org.testng.Assert;

public class LoginTest extends BaseTest {

    @Test
    public void validLoginTest() {

        driver.get("https://www.saucedemo.com/");

        LoginPage login = new LoginPage(driver);

        login.enterUsername("standard_user");
        login.enterPassword("secret_sauce");
        login.clickLogin();
        Assert.assertTrue(driver.getCurrentUrl().contains("inventory"),
        "Login was not successful");

        System.out.println("Login test executed!");
    }
}