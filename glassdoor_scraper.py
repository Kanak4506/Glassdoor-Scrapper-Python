from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException

import time
import pandas as pd
import random



def getJobs(keyword, numJobs, verbose, sleepTime):
    options = Options()
    options.add_argument(r"--user-data-dir=D:\selenium-profile")
    driver = webdriver.Chrome()

    url = (
        "https://www.glassdoor.co.in/Job/jobs.htm?"
        f"suggestCount=0&suggestChosen=false&clickSource=searchBtn"
        f"&typedKeyword={keyword}&sc.keyword={keyword}"
        "&locT=&locId=&jobType=&countryRedirect=true"
    )

    driver.get(url)

    time.sleep(random.uniform(3, 6))

    jobs = []

    while len(jobs) < numJobs:

        # /*********************************************/
        # # Login Popup

        try:
            driver.find_element(
                By.XPATH, '//button[@aria-label="Close authentication modal"]'
            ).click()
            print("Popup closed")
        except:
            pass

        # /*********************************************/
        # all job cards

        jobCards = driver.find_elements(
            By.CLASS_NAME, "JobCardWrapper_easyApplyLabelNoWrap__PtpgT"
        )

        print(f"Found {len(jobCards)} job cards")

        # /*********************************************/
        # Iterating over job cards

        for i in range(len(jobCards)):
            if len(jobs) >= numJobs:
                break

            # Re-fetch every iteration
            jobCards = driver.find_elements(
                By.CLASS_NAME, "JobCardWrapper_easyApplyLabelNoWrap__PtpgT"
            )

            if i >= len(jobCards):
                break

            print(f"\nProcessing Job {i+1}")

            # /*********************************************/
            # # Login Popup

            try:
                driver.find_element(
                    By.XPATH, '//button[@aria-label="Close authentication modal"]'
                ).click()
                print("Popup closed")
            except:
                pass

            # /*********************************************/

            try:
                driver.execute_script(
                    "arguments[0].scrollIntoView({block: 'center'});", jobCards[i]
                )

                time.sleep(1)

                jobCards[i].click()
            except Exception as e:
                print("Unable to click", e)
                continue

            time.sleep(3)

            rightPanel = driver.find_element(
                By.CLASS_NAME, "JobDetails_jobDetailsContainer__y9P3L"
            )

            # /*********************************************/

            # # Scrape

            try:
                company = rightPanel.find_element(
                    By.CLASS_NAME, "heading_Subhead__jiUbT"
                ).text

                title = rightPanel.find_element(
                    By.CLASS_NAME, "heading_Level1__w42c9"
                ).text

                location = rightPanel.find_element(
                    By.CLASS_NAME, "JobDetails_badgeStyle__xaoxT"
                ).text
            except Exception as e:
                print("Error scraping basic info: ", e)
                continue

            # /*********************************************/
            # Salary

            try:
                salary = rightPanel.find_element(
                    By.CLASS_NAME, "JobCard_salaryEstimate__QpbTW"
                ).text
            except:
                salary = None

            # /*********************************************/
            # Rating

            try:
                rating = rightPanel.find_element(
                    By.CLASS_NAME, "rating-single-star_RatingText__5fdjN"
                ).text
            except:
                rating = None

            # /*********************************************/
            # Description

            try:
                description_container = driver.find_element(
                    By.CLASS_NAME, "JobDetails_jobDescription__uW_fK"
                )

                print(description_container.get_attribute("innerHTML"))
                description = rightPanel.find_element(
                    By.CLASS_NAME, "JobDetails_jobDescription__uW_fK"
                ).text
            except:
                description = None

            # /*********************************************/
            # Save

            jobs.append(
                {
                    "Job Title": title,
                    "Company": company,
                    "Location": location,
                    "Salary": salary,
                    "Rating": rating,
                    "Description": description,
                }
            )

            if verbose:

                print("-" * 60)
                print("Title      :", title)
                print("Company    :", company)
                print("Location   :", location)
                print("Salary     :", salary)
                print("Rating     :", rating)
                print("-" * 60)

        # /*********************************************/
        # Load More

        try:

            load_more = driver.find_element(
                By.XPATH, '//button[@data-test="load-more"]'
            )

            driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center'});", load_more
            )

            time.sleep(random.uniform(1,2))

            # Click it
            driver.execute_script("arguments[0].click();", load_more)
            print("Load more clicked")

            time.sleep(random.uniform(1,2))

        except NoSuchElementException:

            print("No Load More button found.")
            break
        input("Enter to continue...")

    driver.quit()

    return pd.DataFrame(jobs)
