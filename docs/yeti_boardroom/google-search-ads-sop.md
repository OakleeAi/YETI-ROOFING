<!-- Extracted from Jason Wojo's Ad Vault / Boardroom doc — Google Search Ads SOP tab -->

# Google Search Ads  

# **Step-by-Step: Launch Google Search Campaign (Lead Gen)**

  

***Step 1: Step by step guide to create a campaign in Google ads***

[***https://www.loom.com/share/579ed4ca01de426b9d913d1760542c2a***](https://www.loom.com/share/579ed4ca01de426b9d913d1760542c2a)

### **1. Go to Google Ads Dashboard**

  - Open Google Ads
  - Click **“+ New Campaign”** (blue button)

### **2. Select Campaign Objective**

  - Choose **“Leads”**
  - Click **Continue**

If you don’t see conversions yet, you can choose:

  - “Create a campaign without a goal’s guidance”

### **3. Select Campaign Type**

  - Click **“Search”**
  - Click **Continue**

### **4. Select Conversion Goals**

  - Choose:
      
      - Website leads (form submissions)
      - Phone calls (if applicable)
  - Click **Continue**

### **5. Name Your Campaign**

  - Enter a clear name like:
      
      - Search | Roofing | Leads | City
  - Click **Continue**

### **6. Networks Settings**

  - Uncheck:
      
      - Display Network
  - Keep:
      
      - Search Network

This keeps traffic high intent.

### **7. Location Targeting**

  - Enter your target location (city, radius, etc.)
  - Click:
      
      - **Location options**
      - Select → **Presence: People in or regularly in your locations**

### **8. Language**

  - Select:
      
      - English (or your target language)

### **9. Audience Segments (Optional)**

  - Click **Browse**
  - Add relevant audiences (Observation mode)
  - Click **Next**

### **10. Budget**

  - Enter daily budget  
     Example:
      
      - ₹1500/day (or based on your plan)

### **11. Bidding**

  - Select:
      
      - **Clicks** (Manual CPC) → for control  
         OR
      - **Conversions** (if tracking is ready)

If selecting clicks:

  - Turn ON → “Maximize clicks”
  - Set max CPC limit (optional)

### **12. Ad Group Setup**

  - Name your ad group:
      
      - Example: Roof Repair

### **Add Keywords:**

Use:

  - "roof repair near me"
  - \[roof repair near me\]
  - "fix roof leak"

Add 5–15 tightly related keywords

Click **Next**

  

***Step 2: Step by step guide of Keyword Selection + Ad creation on Google ads***

[***https://www.loom.com/share/908bc7a3aab74ddeb2196ddc45afedaa***](https://www.loom.com/share/908bc7a3aab74ddeb2196ddc45afedaa)

### **13. Create Your Ads**

#### **Final URL:**

  - Add landing page link

#### **Headlines (add 8–15):**

  - Roof Repair in \[City\]
  - Same Day Service
  - Free Estimate
  - Licensed & Insured

#### **Descriptions (add 3–4):**

  - Need urgent roof repair? Call now for fast service & free quote.
  - Trusted local experts. Affordable pricing. Book today.

Click **Done**

### **14. Add Extensions (Important)**

#### **Add:**

  - Sitelinks → Services, Contact, About
  - Callouts → Free Estimate, 24/7 Service
  - Call Extension → Phone number

Click **Next**

### **15. Review & Publish**

  - Check all settings
  - Click **Publish Campaign**

  

  

### **Conversion Tracking**

  

***Step 3: Conversion Tracking***

***A: Creation of Google Tag Manager:***[ ***https://www.loom.com/share/082aa5e895ec475c8c6293c4506eb590***](https://www.loom.com/share/082aa5e895ec475c8c6293c4506eb590)

  

***B: Integration of GTM & GHL:***[ ***https://www.loom.com/share/75f15860592345f9a22e95de2dc72a0b***](https://www.loom.com/share/75f15860592345f9a22e95de2dc72a0b)

  

***C: Create conversion tag in Google ads using GTM:*** [ ***https://www.loom.com/share/a80b86085cd942e1ba30fb787fb816f8***](https://www.loom.com/share/a80b86085cd942e1ba30fb787fb816f8)

  

#### **Phase 1 — Set up GTM on your GHL landing page**

**Step 1: Create a GTM account & container**

1.  Go to tagmanager.google.com and sign in
2.  Click **Create Account** → give it a name (client name) and container name (website URL)
3.  Select **Web** as the target platform
4.  Click **Create** — GTM will show you two code snippets

**Step 2: Install GTM on your GHL landing page**

1.  In GHL, go to **Sites → Funnels** (or Pages, depending on your setup)
2.  Open the funnel/page editor and go to **Settings**
3.  Find the **Header tracking code** field — paste the GTM \<head\> snippet there
4.  Find the **Body tracking code** field — paste the GTM \<body\> snippet there
5.  Save and publish the page

#### **Phase 2 — Create the conversion action in Google Ads**

**Step 3: Set up the conversion in Google Ads**

1.  In Google Ads, go to **Goals → Conversions → + New conversion action**
2.  Select **Website**
3.  Enter your GHL landing page domain and click **Scan**
4.  Choose **Add a conversion action manually**
5.  Fill in:
      
      - Category: **Submit lead form**
      - Conversion name: something clear, e.g. GHL - Form Submit - \[Service\]
      - Value: set a value or use "Don't assign a value"
      - Count: **One** (for lead gen — you want one conversion per form, not multiple)
      - Click-through conversion window: **30 days**
      - View-through window: **1 day**
      - Attribution model: **Data-driven** (or Last click if data-driven isn't available yet)
6.  Click **Save and continue**
7.  Select **Use Google Tag Manager** as your tag setup method
8.  Note down the **Conversion ID** and **Conversion Label** — you'll need these in GTM

#### **Phase 3 — Configure GTM trigger for GHL form submission**

GHL forms don't always fire a standard form submit DOM event, so you need to detect the thank-you state. There are two reliable methods:

**Thank you page / URL redirect (simplest)**

If GHL redirects to a thank-you URL after submission (e.g. /thank-you):

1.  In GTM, go to **Triggers → New**
2.  Trigger type: **Page View**
3.  Set it to fire on **Some Page Views**
4.  Condition: Page URL → contains → /thank-you (or whatever your redirect URL is)
5.  Name it: Trigger - GHL Form Submit Thank You

#### **Phase 4 — Create the Google Ads conversion tag in GTM**

**Step 4: Build the tag**

1.  In GTM, go to **Tags → New**
2.  Tag type: **Google Ads Conversion Tracking**
3.  Fill in:
      
      - Conversion ID: *(paste from Google Ads)*
      - Conversion Label: *(paste from Google Ads)*
      - Conversion Value: leave blank or set a fixed value
      - Conversion Currency: your currency (e.g. USD)
      - Order ID: leave blank for lead gen
4.  Under **Triggering**, select the trigger you created in Phase 3
5.  Name the tag: Tag - Google Ads - GHL Form Submit
6.  Click **Save**

#### **Phase 5 — Test & verify**

**Step 5: Test in GTM Preview mode**

1.  In GTM, click **Preview** (top right)
2.  Enter your GHL landing page URL and click **Connect**
3.  Fill out and submit the form on your page
4.  In the Tag Assistant panel, confirm:
      
      - Your trigger fired
      - Your Google Ads conversion tag shows as **Fired**
      - It did not fire on the page load — only on form submit

**Step 6: Verify in Google Ads**

1.  Go to **Goals → Conversions** in Google Ads
2.  Find your conversion action — the status should change from "Unverified" to **"Recording conversions"** within 24–48 hours after a test conversion
3.  You can also use **Google Tag Assistant Legacy** or the **Diagnostics** tab to confirm the tag is receiving hits

#### **Phase 6 — Publish & set as primary conversion**

**Step 7: Publish your GTM container**

1.  In GTM, click **Submit** (top right)
2.  Add a version name: v1 - GHL Form Submit Tracking
3.  Click **Publish**

**Step 8: Set the conversion as Primary in Google Ads**

1.  Go to **Goals → Conversions**
2.  Find your conversion action → click the three dots → **Edit**
3.  Under "Primary action for bidding", confirm it is set to **Primary** (not Secondary)
4.  This ensures Google's bidding algorithms optimise toward this conversion

  

#### **Quick checklist before going live**

  - GTM container installed in GHL (head + body snippets)
  - Conversion action created in Google Ads with correct ID + label
  - GTM trigger scoped to form submit or thank-you URL only
  - Google Ads conversion tag created and linked to trigger
  - Tag tested in GTM Preview mode — fires only on submit
  - GTM container published
  - Conversion set as Primary in Google Ads
  - Confirmed "Recording conversions" status in Google Ads within 48 hours
