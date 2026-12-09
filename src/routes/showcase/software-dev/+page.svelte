<script lang="ts">
	const mutedDivider: {
		startColor: string;
		middleColor: string;
		endColor: string;
	} = {
		startColor: '#c0c0c01a',
		middleColor: '#c0c0c01a',
		endColor: '#c0c0c01a'
	};

	// Custom component
	import ShowcaseHeader from '#lib/components/showcase/ShowcaseHeader.svelte';
	import Expander from '#lib/components/Expander.svelte';
	import Divider from '#lib/components/Divider.svelte';
</script>

<svelte:head>
	<link
		rel="icon"
		href="https://daryldao.com/wp-content/uploads/2024/12/cropped-dallc2b7e-2024-12-23-15.46.41-a-minimalist-site-icon-featuring-the-letter-d-in-a-cyberpunk-tokyo-night-theme.-the-letter-d-is-a-simple-bold-sans-serif-font-illuminated-in-neo.webp"
	/>
	<title>Software Development | Daryl Dao | Portfolio</title>
	<meta
		name="description"
		content="Find out about whom and how Daryl developed softwares and websites for!"
	/>
	<link rel="canonical" href="https://daryldao.com/showcase/software-dev" />

	<meta property="og:type" content="website" />
	<meta property="og:title" content="Software Development | Daryl Dao | Portfolio" />
	<meta
		property="og:description"
		content="Find out about whom and how Daryl developed softwares and websites for!"
	/>
	<meta property="og:url" content="https://daryldao.com/showcase/software-dev" />
</svelte:head>

<div class="layout-organiser-thingy">
	<ShowcaseHeader icon={'computer'} title={'Softwares & Websites'} colour={'#13dbb7'} />
	<div class="still-the-content-protecting-thingy">
		<Expander
			header={'Kashy Australia'}
			subheader={'2024-present'}
			bgColour={'#d4452d'}
			headerColour={'#fff'}
			subheaderColour={'#c0c0c0'}
		>
			<section class="kashy-contents many-things-i-worked-on">
				<p>
					I led my Capstone team and took on the project to rebrand Kashy Australia's
					customer-facing website and bring a modern touch to their website that was hosted on a
					third-party provider for a while. We took inspiration from the current design of their
					website and redone the design with more modern components and a modern framework in React
					TypeScript, while not compromised the basic functionalities that have worked for the
					company and their customers.
				</p>
				<p>
					The result was a front-end website that retains the structure of the previous website, but
					with a modern look and compatible with mobile devices and SEO-friendly. We also developed
					and attached a backend that connects to the company’s AWS database to streamline the
					website’s functionality and allow for constant update of data.
				</p>
				<p>
					Along with another member of my Capstone team, I officially joined Kashy and continued
					beyond our Capstone project to work on their second website, focusing on the internal
					operations of the company. Also using React TypeScript and ExpressJS, we developed a
					web-based dashboard that interacts directly with the company’s AWS database via MySQL
					queries, which removed the company’s need to maintain and update data on Excel
					spreadsheets. An internal application was also developed using Python for heavier and more
					complex operations like extracting data from PDF files or generating IDs from user inputs.
				</p>
			</section>
		</Expander>
		<Expander
			header={'BSD Robotics'}
			subheader={'2024'}
			bgColour={'#e23126'}
			headerColour={'#fff'}
			subheaderColour={'#c0c0c0'}
		>
			<section class="bsd-contents many-things-i-worked-on">
				<h2 class="background-header">Background</h2>
				<p>
					In early 2024, I joined BSD Robotics to work on an internal project which focused on
					migrating the company's existing data on various Excel spreadsheets onto a centralised
					server hosted by the company and building an internal web portal for the staff's data
					management process. Working directly with the company's founder, I assessed existing data
					and evaluated options for the migration process, while also building prototypes for the
					internal web portal.
				</p>
				<Divider {...mutedDivider} thickness={'2px'} />
				<h2 class="research-header">Work</h2>
				<p>
					An assessment of the data stored on Excel spreadsheets was followed by the creation of a
					relational database aimed to bring scattered data across many spreadsheets under the same
					roof and establish relationships between relevant data points. This was done to increase
					the robustness of the database while also allowed staff members to extract necessary
					insights that were relevant to their daily work. After receiving feedback from the founder
					and company's staff to improve the database structure, I then established the new
					relational database on the company's local server using SQL and laid the foundation for
					future improvements and deployment of the database.
				</p>
				<p>
					BSD's new internal web portal was also created alongside the database's creation. The
					portal first existed in prototype form, going from low-fidelity through to high-fidelity
					with constant improvements made through continuous feedback from the company's founder and
					technology lead. Once the final prototype and technology were agreed upon, I took on the
					responsibility of building both the portal's frontend and backend using React, TypeScript,
					and ExpressJS. The portal's frontend served the purpose of making the staff's interactions
					with the database as easy as possible, while the backend handled and translated requests
					made by the frontend into SQL queries that could be used to retrieve data, then packed the
					database's response to send through to the frontend for displaying on the portal's
					interface.
				</p>
				<Divider {...mutedDivider} thickness={'2px'} />
				<h2 class="effects-header">Effects</h2>
				<p>
					The project oversaw the successful deployment of both the database and the web portal's
					first iteration into production, which increased the staff's working efficiency by 20% and
					freed up more time for the staff to work on their specialties. Following the project's
					conclusion, the founder also reported to me that the database and the web portal had
					received upgrades and became an integral part of the company's workflow.
				</p>
			</section>
		</Expander>
	</div>
</div>

<style>
	.layout-organiser-thingy {
		display: flex;
		flex-direction: column;
		width: 90dvw;
		min-height: 0;
		margin-inline: auto;
	}

	.still-the-content-protecting-thingy {
		width: 90%;
		min-height: 0;
		display: flex;
		flex-direction: column;
		gap: 1rem;
		margin-top: 2rem;
		margin-inline: auto;
	}

	.still-the-content-protecting-thingy p {
		color: #fff;
	}

	.many-things-i-worked-on {
		width: 100%;
		display: flex;
		flex-direction: column;
		gap: 0.5rem;
	}
</style>
