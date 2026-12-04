<script lang="ts">
	import favicon from '#lib/assets/favicon.jpg';

	// Custom component
	import ShowcaseHeader from '#lib/components/showcase/ShowcaseHeader.svelte';
	import Expander from '#lib/components/Expander.svelte';
</script>

<svelte:head>
	<link rel="icon" href={favicon} />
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
			<div class="kashy-contents many-things-i-worked-on">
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
					Along with another member of my Capstone team, I continued beyond our Capstone project to
					work with Kashy for their second website, this time focused on the internal operations of
					the company. Also using React TypeScript and ExpressJS, we developed a web-based dashboard
					that interacts directly with the company’s AWS database via MySQL queries, which removed
					the company’s need to maintain and update data on Excel spreadsheets. An internal
					application was also developed using Python for heavier and more complex operations like
					extracting data from PDF files or generating IDs from user inputs.
				</p>
			</div>
		</Expander>
		<Expander
			header={'BSD Robotics'}
			subheader={'2024'}
			bgColour={'#e23126'}
			headerColour={'#fff'}
			subheaderColour={'#c0c0c0'}
		>
			<p>Coming soon!</p>
		</Expander>
	</div>
</div>

<style>
	.layout-organiser-thingy {
		display: flex;
		flex-direction: column;
		width: 90dvw;
		height: 95dvh;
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
