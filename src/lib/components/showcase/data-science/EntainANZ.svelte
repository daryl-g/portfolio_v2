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

	// Custom components
	import Expander from '#lib/components/Expander.svelte';
	import Divider from '#lib/components/Divider.svelte';
</script>

<Expander header={'Entain Australia & New Zealand'} bgColour={'#8545dc'} headerColour={'#fff'}>
	<section class="entain-contents many-things-i-worked-on">
		<h2 class="background-header">Background</h2>
		<p>
			In mid-2024, I joined Entain Australia & New Zealand as a Data Scientist in the Trading
			Development team, which was responsible for using data and up-to-date technology to create
			tools and products that assisted racing and sports traders in determining odds and available
			betting markets for daily and weekly racing and sports events. My responsibility included
			building and maintaining machine learning models for customer-related metrics, building
			dashboards that were used by various teams across the business, maintaining the team's
			existing tools and platforms, and keeping the team's codebase and technology up-to-date.
		</p>
		<Divider {...mutedDivider} thickness={'2px'} />
		<h2 class="research-header">Work</h2>
		<h3>Building data-driven tools and platforms that assist traders</h3>
		<p>
			In a technology-and-data-driven environment and team, I was encouraged to use my existing
			knowledge about sports and technology to build products that could surface data to traders in
			a timely manner. But one problem that I noticed was many data endpoints were scattered across
			spreadsheets, static dashboards, and applications that did not use all of the available data.
			I tackled this problem by suggesting merging and blending all data endpoints into one
			centralised hub and building interactive dashboards to encourage further exploration of the
			available data.
		</p>
		<p>
			I led the process of building various dashboards that were implemented and deployed into
			production, all of which were later used by traders to assist their decision-making process. I
			was also responsible for automating the process of injecting data from provided APIs into the
			company's data warehouse, then processed and prepared the data for displaying on the
			dashboards that were built. Throughout this process, I collaborated with my team members in
			the process of creating dashboards and deploying them onto the company's cloud platform, while
			also assisting with various other programming-related queries.
		</p>
		<h3>Maintaining machine learning models for customer-related metrics</h3>
		<p>
			I was responsible for maintaining various machine learning models related to customer metrics
			and pricing. Many models were pre-built by past team members using a mix of different
			programming languages, including Python and Golang, but were not kept up-to-date after the
			departure of such team members. I took the initiative to learn Golang to understand the
			codebase while also performed some necessary migration and refactoring steps using Python and
			kept the codebase up-to-date with the functionalities and packages that both Python and Golang
			offered.
		</p>
		<p>
			As part of my responsibility to maintain the team's machine learning models, I was also
			involved in the process of building new metrics and models. Having been tasked with training
			models and validating its accuracy, I collected necessary data from the company's data
			warehouse using SQL and performed many accuracy tests to validate that the models could
			achieve a prediction accuracy of 90% or better.
		</p>
		<h3>Keeping products and codebase up-to-date with the latest technology</h3>
		<p>
			As a naturally curious person, I was tasked to stay up-to-date with the latest technology and
			implement new solutions where required. This led to me spending many hours watching sports and
			technology conference talks and reading about technologies that were being implemented by
			other companies and sports organisations. The result of this was the introduction of
			interactive Streamlit dashboards, new cloud technologies, and AI-driven tools into the team's
			daily and weekly workflow.
		</p>
		<Divider {...mutedDivider} thickness={'2px'} />
		<h2 class="effects-header">Effects</h2>
		<p>
			Throughout two years with Entain ANZ, I oversaw many projects that were deployed into
			production and found their ways into many traders' workflow, which assisted them with their
			decisions regarding prices and customer monitoring. I also introduced and assisted the team
			with new technology products that were used across various projects that served other business
			purposes. As a team, we successfully increased the efficiency of the traders' pricing
			methodology and led to more accurate betting prices for the customers, while also monitoring
			and spotting fraudulence customers and customers that could pose a risk to the business as
			early as possible.
		</p>
		<p>
			I also got to meet and work with many amazing colleagues who have welcomed me into the team
			and made my adapting period a lot easier. They have created and nurtured an environment that
			encouraged every team members to grow and develop their skills, while also contribute to
			meaningful projects together. It was in that environment that I got to learn new skills and
			knowledge that contributed to new ideas being made, while also making lasting memories outside
			of normal working time.
		</p>
	</section>
</Expander>

<style>
	.entain-contents {
		display: flex;
		flex-direction: column;
		gap: 0.5rem;
	}
</style>
